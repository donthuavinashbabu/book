# Header Enricher

Spring Integration sample that accepts a `Student` over HTTP, adds static message headers, and copies those header values onto the student before the response is returned.

`HeaderEnricher` adds two static headers (`middleName` and `lastName`, both `UNKNOWN`) and leaves the payload unchanged. [`StudentService`](src/main/java/com/spring/integration/service/StudentService.java) reads those headers and writes them onto the `Student`.

Stack: Java 21, Spring Boot 3.5.10, `spring-boot-starter-web`, `spring-boot-starter-integration`, Lombok. Dependencies are in [pom.xml](pom.xml).

------
# Flow

```mermaid
sequenceDiagram
    participant Client
    participant Controller as StudentController
    participant Gateway as IntegrationGateway
    participant Input as gateway.channel.student.input
    participant Enricher as HeaderEnricher
    participant Save as gateway.channel.student.save.response
    participant Service as StudentService
    participant Reply as temporary reply channel

    Client->>Controller: POST /api/v1/students
    Controller->>Gateway: saveStudent(student)
    Gateway->>Input: Message payload = Student<br/>header replyChannel = temporary channel
    Input->>Enricher: deliver message
    Enricher->>Save: same payload<br/>headers middleName = UNKNOWN<br/>lastName = UNKNOWN
    Save->>Service: saveStudent(message)
    Service->>Service: copy header values onto Student
    Service->>Reply: send enriched Student
    Reply->>Gateway: reply
    Gateway->>Controller: Student
    Controller->>Client: JSON response
```

The channels are `DirectChannel`s, so each step runs on the HTTP request thread. The gateway method returns `Student`, so Spring Integration creates a temporary reply channel, stores it in the `replyChannel` header, and waits until [`StudentService`](src/main/java/com/spring/integration/service/StudentService.java) sends the reply.

| Step | Payload | Headers that matter |
| --- | --- | --- |
| Gateway sends | `{ id, firstName }` from the body | `replyChannel` points at the gateway's temporary channel |
| After `HeaderEnricher` | unchanged | `middleName=UNKNOWN`, `lastName=UNKNOWN`, `replyChannel` still set |
| `StudentService` replies | `middleName` and `lastName` copied from headers | new message; sent on the temporary reply channel |

A body of `{ "id": 100, "firstName": "John" }` comes back as:

```json
{
  "id": 100,
  "firstName": "John",
  "middleName": "UNKNOWN",
  "lastName": "UNKNOWN"
}
```

Any `middleName` or `lastName` sent by the client is replaced by `UNKNOWN`.

------
# Code, in flow order

## 1. App

[App.java](src/main/java/com/spring/integration/App.java) starts the application.

`@SpringBootApplication` boots the web app and component-scans `com.spring.integration`. With `spring-boot-starter-integration` on the classpath, Spring Boot enables Spring Integration and scans this package for `@MessagingGateway` interfaces.

## 2. Student

[Student.java](src/main/java/com/spring/integration/model/Student.java) is the message payload and the HTTP body.

| Field | Role |
| --- | --- |
| `id` | Passed through from the request |
| `firstName` | Passed through from the request |
| `middleName` | Filled in `StudentService` from the `middleName` header |
| `lastName` | Filled in `StudentService` from the `lastName` header |

`@JsonInclude(NON_NULL)` omits null fields from JSON. `@JsonIgnoreProperties(ignoreUnknown = true)` ignores unknown JSON properties during deserialization.

## 3. Constants

[Constants.java](src/main/java/com/spring/integration/utils/Constants.java) holds the channel names used by the gateway, the enricher, and the service activator.

| Constant | Value | Who uses it |
| --- | --- | --- |
| `GATEWAY_CHANNEL_STUDENT_INPUT` | `gateway.channel.student.input` | `@Gateway` request channel and `HeaderEnricher` input |
| `GATEWAY_CHANNEL_STUDENT_SAVE_RESPONSE` | `gateway.channel.student.save.response` | `HeaderEnricher` output and `StudentService` input |

The class is not instantiable (`@NoArgsConstructor(access = PRIVATE)`). No beans are declared under these names. Spring Integration creates a `DirectChannel` for each name when it processes the annotations.

## 4. StudentController

[StudentController.java](src/main/java/com/spring/integration/controller/StudentController.java) is the HTTP entry point.

`POST /api/v1/students` consumes and produces JSON. `saveStudent` deserializes the body into a `Student` and returns whatever `integrationGateway.saveStudent(student)` returns. The controller does not set headers or default names.

## 5. IntegrationGateway

[IntegrationGateway.java](src/main/java/com/spring/integration/config/gateway/IntegrationGateway.java) is the bridge from plain Java into the integration flow.

`@MessagingGateway` makes Spring Integration implement this interface as a proxy. `saveStudent` is marked `@Gateway(requestChannel = GATEWAY_CHANNEL_STUDENT_INPUT)`:

- The `Student` argument becomes the message payload.
- The proxy sends that message to `gateway.channel.student.input`.
- Because the method returns `Student` and no reply channel is named, the proxy adds a temporary reply channel header and blocks until a reply arrives.
- The reply payload is returned to the controller.

## 6. IntegrationConfig

[IntegrationConfig.java](src/main/java/com/spring/integration/config/IntegrationConfig.java) defines the header enricher.

`headerEnricher` is a `@Bean` and a `@Transformer`:

- Input: `gateway.channel.student.input`
- Output: `gateway.channel.student.save.response`

It builds a map of header name to `StaticHeaderValueMessageProcessor`:

- `middleName` → `UNKNOWN`
- `lastName` → `UNKNOWN`

`HeaderEnricher` copies the incoming message, writes those two headers, and leaves the `Student` payload as it is. Headers it does not override, including `replyChannel`, stay on the message so the service activator can still answer the gateway.

`requestChannel()` and `replyChannel()` each build a `DirectChannel`. The gateway, transformer, and service activator reference the names in [Constants.java](src/main/java/com/spring/integration/utils/Constants.java), so those two beans sit outside the request path. Spring Integration creates the live channels from the annotation names.

## 7. StudentService

[StudentService.java](src/main/java/com/spring/integration/service/StudentService.java) finishes the flow.

`saveStudent` is a `@ServiceActivator` on `gateway.channel.student.save.response`. The method returns `void` and sends the gateway reply itself:

1. Read `replyChannel` from the message headers. That is the temporary channel the gateway is waiting on.
2. Read the `Student` payload.
3. Set `student.middleName` from the `middleName` header and `student.lastName` from the `lastName` header.
4. Build a new message whose payload is that student.
5. `replyChannel.send(...)` unblocks the gateway, which returns the student to the controller.

------
# Run

From this directory:

```bash
mvn spring-boot:run
```

The app listens on port `8080`. Import [files/header-enricher.postman_collection.json](files/header-enricher.postman_collection.json), or call:

```bash
curl -X POST http://localhost:8080/api/v1/students -H "Content-Type: application/json" -d "{\"id\": 100, \"firstName\": \"John\"}"
```
