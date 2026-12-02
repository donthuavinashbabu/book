# Gateway Annotations

Spring Integration sample that accepts a name over HTTP and returns a greeting. A `@MessagingGateway` turns the method call into a message. A `@ServiceActivator` builds the greeting and sends it back on the gateway's reply channel.

Stack: Java 21, Spring Boot 3.5.10, `spring-boot-starter-web`, `spring-boot-starter-integration`, Lombok. Dependencies are in [pom.xml](pom.xml).

------
# Flow

```mermaid
sequenceDiagram
    participant Client
    participant Controller as AppController
    participant Gateway as IntegrationGateway
    participant Channel as integration.gateway.channel.send.message
    participant Service as IntegrationService
    participant Reply as temporary reply channel

    Client->>Controller: GET /api/v1/greet/{name}
    Controller->>Gateway: sendMessage(name)
    Gateway->>Channel: Message payload = name<br/>header replyChannel = temporary channel
    Channel->>Service: sendMessage(message)
    Service->>Service: build "Hello {name}, Welcome to Spring Integration"
    Service->>Reply: send greeting
    Reply->>Gateway: reply payload
    Gateway->>Controller: String
    Controller->>Client: text/plain
```

The live channel is a `DirectChannel`, so the service activator runs on the HTTP request thread. `IntegrationGateway.sendMessage` returns `String` and does not name a reply channel, so the gateway proxy creates a temporary reply channel, stores it in the `replyChannel` header, and blocks until [`IntegrationService`](src/main/java/com/spring/integration/service/IntegrationService.java) sends the greeting.

| Step | Payload | What happens |
| --- | --- | --- |
| Gateway sends | the path variable, for example `John` | `replyChannel` points at the gateway's temporary channel |
| `IntegrationService` reads the message | same string | logs headers and payload, then builds the greeting |
| `IntegrationService` replies | `Hello John, Welcome to Spring Integration` | new message, sent on the temporary reply channel |

`GET /api/v1/greet/John` returns:

```text
Hello John, Welcome to Spring Integration
```

------
# Code, in flow order

## 1. App

[App.java](src/main/java/com/spring/integration/App.java) starts the application.

| Annotation | Role |
| --- | --- |
| `@SpringBootApplication` | Boots the web app and component-scans `com.spring.integration` |
| `@EnableIntegration` | Turns on Spring Integration infrastructure. The integration starter already does this; the annotation is explicit so this configuration stands on its own when other configuration classes are present |
| `@IntegrationComponentScan` | Registers `@MessagingGateway` interfaces in this package as proxy beans. This is what makes `IntegrationGateway` injectable |

`main` calls `SpringApplication.run(App.class, args)`.

## 2. Constants

[Constants.java](src/main/java/com/spring/integration/util/Constants.java) holds the channel name shared by the gateway and the service activator.

| Constant | Value | Who uses it |
| --- | --- | --- |
| `GATEWAY_CHANNEL_SEND_MESSAGE` | `integration.gateway.channel.send.message` | `@Gateway` request channel and `@ServiceActivator` input channel |

The class is `final` and not instantiable (`@NoArgsConstructor(access = PRIVATE)`). No bean is declared under this name. Spring Integration creates a `DirectChannel` for it when it processes the annotations.

## 3. IntegrationConfig

[IntegrationConfig.java](src/main/java/com/spring/integration/config/IntegrationConfig.java) declares two channel beans.

`requestChannel()` and `replyChannel()` each return a new `DirectChannel`. Bean names come from the method names, so the context contains channels named `requestChannel` and `replyChannel`.

The gateway and the service activator reference `integration.gateway.channel.send.message` from [Constants.java](src/main/java/com/spring/integration/util/Constants.java), so these two beans sit outside the request path. The reply travels on the temporary channel stored in the message header, not on the `replyChannel` bean.

## 4. AppController

[AppController.java](src/main/java/com/spring/integration/controller/AppController.java) is the HTTP entry point.

`GET /api/v1/greet/{name}` produces `text/plain`. `sendMessage` reads the `name` path variable and returns whatever `integrationGateway.sendMessage(name)` returns. The controller does not build the greeting.

`IntegrationGateway` is injected with `@Autowired`.

## 5. IntegrationGateway

[IntegrationGateway.java](src/main/java/com/spring/integration/service/IntegrationGateway.java) is the bridge from a plain Java call into the integration flow.

`@MessagingGateway` tells Spring Integration to implement this interface as a proxy. `sendMessage` is marked `@Gateway(requestChannel = GATEWAY_CHANNEL_SEND_MESSAGE)`:

- The `String` argument becomes the message payload.
- The proxy sends that message to `integration.gateway.channel.send.message`.
- Because the method returns `String` and no reply channel is named on `@Gateway`, the proxy adds a temporary reply channel header and blocks until a reply arrives.
- The reply payload is returned to the controller as a `String`.

## 6. IntegrationService

[IntegrationService.java](src/main/java/com/spring/integration/service/IntegrationService.java) handles the message and answers the gateway.

`sendMessage` is a `@ServiceActivator` subscribed to `integration.gateway.channel.send.message`. The method returns `void`, so the framework does not send a return value. The method sends the gateway reply itself:

1. Log that the activator ran.
2. Read `MessageHeaders` and the `String` payload, and log both.
3. Build `Hello {payload}, Welcome to Spring Integration`.
4. Read `replyChannel` from the headers. That is the temporary channel the gateway is waiting on.
5. Build a new message with `MessageBuilder.withPayload(newMessageStr)`.
6. `replyChannel.send(newMessage)` unblocks the gateway, which returns the greeting to the controller.

`MessageBuilder.fromMessage(message)` is called and its result is not used. The reply is the new payload-only message from the next line, so original headers are not copied onto it. The gateway only needs the payload.

------
# Run

From this directory:

```bash
mvn spring-boot:run
```

The app listens on port `8080`. Import [files/gateway-annotations.postman_collection.json](files/gateway-annotations.postman_collection.json), or call:

```bash
curl http://localhost:8080/api/v1/greet/John
```
