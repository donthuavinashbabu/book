# Transformer

Spring Integration sample that accepts a `Student` over HTTP, converts it to JSON and back to a `Student`, uppercases `name` and `course`, and returns the result as plain text.

Two transformers do the conversion. [`ObjectToJsonTransformer`](src/main/java/com/spring/integration/config/IntegrationConfig.java) writes the `Student` as a JSON string. [`JsonToObjectTransformer`](src/main/java/com/spring/integration/config/IntegrationConfig.java) reads that JSON back into a `Student`. [`StudentService`](src/main/java/com/spring/integration/service/StudentService.java) sits on either side of the second transformer: it logs the JSON, then uppercases the restored object and answers the gateway.

Stack: Java 8, Spring Boot 2.7.6, `spring-boot-starter-web`, `spring-boot-starter-integration`, Lombok. Dependencies are in [pom.xml](pom.xml).

------
# Flow

```mermaid
sequenceDiagram
    participant Client
    participant Controller as StudentController
    participant Gateway as IntegrationGateway
    participant Input as gateway.channel.student.input
    participant ToJson as ObjectToJsonTransformer
    participant ObjectToJson as gateway.channel.objectToJson
    participant Receive as StudentService.receiveMessage
    participant JsonToObject as gateway.channel.jsonToObject
    participant ToObject as JsonToObjectTransformer
    participant Response as gateway.channel.jsonToObject.to.response
    participant Process as StudentService.processJsonToObject
    participant Reply as temporary reply channel

    Client->>Controller: POST /api/v1/student
    Controller->>Gateway: processStudent(student)
    Gateway->>Input: payload = Student<br/>header replyChannel = temporary channel
    Input->>ToJson: deliver message
    ToJson->>ObjectToJson: payload = JSON string
    ObjectToJson->>Receive: receiveMessage(message)
    Receive->>JsonToObject: same JSON string
    JsonToObject->>ToObject: deliver message
    ToObject->>Response: payload = Student
    Response->>Process: processJsonToObject(message)
    Process->>Process: uppercase name and course
    Process->>Reply: payload = student.toString()
    Reply->>Gateway: String
    Gateway->>Controller: String
    Controller->>Client: text/plain response
```

Each channel in that diagram is a `DirectChannel`, so every step runs on the HTTP request thread. [`IntegrationGateway.processStudent`](src/main/java/com/spring/integration/service/IntegrationGateway.java) returns `String` and names no reply channel, so the gateway proxy creates a temporary reply channel, stores it in the `replyChannel` header, and waits. Headers, including `replyChannel`, travel with the message through both transformers and `receiveMessage`. [`processJsonToObject`](src/main/java/com/spring/integration/service/StudentService.java) sends the final string on that temporary channel.

| Step | Payload |
| --- | --- |
| Gateway sends | `Student` from the JSON body |
| After `ObjectToJsonTransformer` | JSON string, for example `{"id":100,"name":"John","course":"Spring Integration"}` |
| After `receiveMessage` | the same JSON string |
| After `JsonToObjectTransformer` | `Student` again, same field values |
| Gateway reply | `student.toString()` after `name` and `course` are uppercased |

A body of `{ "id": 100, "name": "John", "course": "Spring Integration" }` comes back as text:

```
Student(id=100, name=JOHN, course=SPRING INTEGRATION)
```

`Student.toString()` is the method Lombok generates from `@Data`. The response content type is `text/plain`.

------
# Code, in flow order

## 1. App

[App.java](src/main/java/com/spring/integration/App.java) starts the application.

```java
@EnableIntegration
@IntegrationComponentScan
@SpringBootApplication
public class App {

    public static void main(String[] args) {
        SpringApplication.run(App.class, args);
    }

}
```

`main` boots the Spring context. `@SpringBootApplication` starts the web application and component-scans `com.spring.integration`, which picks up the controller, the service, and `IntegrationConfig`. `@EnableIntegration` turns on Spring Integration infrastructure. `@IntegrationComponentScan` scans this package for `@MessagingGateway` interfaces and registers a proxy for `IntegrationGateway`.

## 2. Student

[Student.java](src/main/java/com/spring/integration/model/Student.java) is the HTTP body and the object that the transformers convert.

| Field | Role |
| --- | --- |
| `id` | Passed through from the request |
| `name` | Passed through, then uppercased in `processJsonToObject` |
| `course` | Passed through, then uppercased in `processJsonToObject` |

Lombok `@Data` generates getters, setters, `equals`, `hashCode`, and `toString`. `@NoArgsConstructor` supplies the constructor Jackson uses when `JsonToObjectTransformer` rebuilds the object. `@AllArgsConstructor` and `@Builder` are also present. The gateway reply is this class's `toString()`, which looks like `Student(id=100, name=JOHN, course=SPRING INTEGRATION)`.

## 3. Constants

[Constants.java](src/main/java/com/spring/integration/util/Constants.java) holds the channel names shared by the gateway, the transformers, and the service activators.

| Constant | Value | Who uses it |
| --- | --- | --- |
| `GATEWAY_CHANNEL_STUDENT_INPUT` | `gateway.channel.student.input` | `@Gateway` request channel and `ObjectToJsonTransformer` input |
| `GATEWAY_CHANNEL_OBJECT_TO_JSON` | `gateway.channel.objectToJson` | `ObjectToJsonTransformer` output and `receiveMessage` input |
| `GATEWAY_CHANNEL_JSON_TO_OBJECT` | `gateway.channel.jsonToObject` | `receiveMessage` output and `JsonToObjectTransformer` input |
| `GATEWAY_CHANNEL_JSON_TO_OBJECT_TO_RESPONSE` | `gateway.channel.jsonToObject.to.response` | `JsonToObjectTransformer` output and `processJsonToObject` input |

The class is `final` and not instantiable (`@NoArgsConstructor(access = PRIVATE)`). No `@Bean` methods are declared under these names. Spring Integration creates a `DirectChannel` for each name when it processes the annotations. Each channel has one subscriber, so a `DirectChannel` hands the message straight to the next endpoint.

## 4. StudentController

[StudentController.java](src/main/java/com/spring/integration/controller/StudentController.java) is the HTTP entry point.

```java
@PostMapping(value = "/api/v1/student", consumes = MediaType.APPLICATION_JSON_VALUE, produces = MediaType.TEXT_PLAIN_VALUE)
public String processStudent(@RequestBody Student student){
    return integrationGateway.processStudent(student);
}
```

`POST /api/v1/student` reads a JSON body into a `Student` and returns the `String` from the gateway as the response body. `@RestController` writes that string directly. `consumes` requires `application/json`. `produces` sets the response to `text/plain`, which matches the `Student.toString()` reply. The controller injects the `IntegrationGateway` proxy with `@Autowired`.

## 5. IntegrationGateway

[IntegrationGateway.java](src/main/java/com/spring/integration/service/IntegrationGateway.java) is the bridge from the controller into the integration flow.

```java
@MessagingGateway
public interface IntegrationGateway {

    @Gateway(requestChannel = Constants.GATEWAY_CHANNEL_STUDENT_INPUT)
    String processStudent(Student student);

}
```

`@MessagingGateway` makes Spring Integration implement this interface as a proxy. `processStudent` is the only gateway method:

- The `Student` argument becomes the message payload.
- The proxy sends that message to `gateway.channel.student.input`.
- The method returns `String` and `@Gateway` names no reply channel, so the proxy adds a temporary `replyChannel` header and blocks until something sends a reply.
- The reply payload is returned to the controller as a `String`.

## 6. IntegrationConfig — object to JSON

[IntegrationConfig.java](src/main/java/com/spring/integration/config/IntegrationConfig.java) defines both transformers and the Jackson mapper they can use. The first transformer is the one subscribed to the gateway's request channel.

```java
@Bean
@Transformer(inputChannel = Constants.GATEWAY_CHANNEL_STUDENT_INPUT, outputChannel = Constants.GATEWAY_CHANNEL_OBJECT_TO_JSON)
public ObjectToJsonTransformer objectToJsonTransformer(){
    return new ObjectToJsonTransformer(getMapper());
}

@Bean
public Jackson2JsonObjectMapper getMapper(){
    ObjectMapper objectMapper = new ObjectMapper();
    return new Jackson2JsonObjectMapper(objectMapper);
}
```

`objectToJsonTransformer` is a `@Bean` and a `@Transformer`:

- Input: `gateway.channel.student.input`
- Output: `gateway.channel.objectToJson`

`ObjectToJsonTransformer` serializes the payload with the supplied mapper. The default result type is a `String`, so the `Student` becomes JSON text such as `{"id":100,"name":"John","course":"Spring Integration"}`. The transformer copies existing headers (including `replyChannel`) onto the new message and sets `contentType` to `application/json`.

`getMapper` wraps a default Jackson `ObjectMapper` in Spring Integration's `Jackson2JsonObjectMapper`. That wrapper is what `ObjectToJsonTransformer` accepts. The `ObjectMapper` here has no custom modules or mixins, so Jackson writes the `Student` properties from the Lombok getters.

`requestChannel()` and `replyChannel()` each build another `DirectChannel` and register it under the bean name `requestChannel` or `replyChannel`. The gateway, transformers, and service activators bind to the four names in [Constants.java](src/main/java/com/spring/integration/util/Constants.java). Spring Integration creates those four channels from the annotation values. The two `@Bean` channels are separate instances.

## 7. StudentService.receiveMessage

[StudentService.java](src/main/java/com/spring/integration/service/StudentService.java) is a `@Component`. Its first service activator runs while the payload is still JSON.

```java
@ServiceActivator(inputChannel = Constants.GATEWAY_CHANNEL_OBJECT_TO_JSON, outputChannel = Constants.GATEWAY_CHANNEL_JSON_TO_OBJECT)
public Message<?> receiveMessage(Message<?> message){
  log.info("Inside receiveMessage");
  log.info("message={}", message);
  return  message;
}
```

`receiveMessage` is subscribed to `gateway.channel.objectToJson` and publishes to `gateway.channel.jsonToObject`. It logs the message and returns the same instance. Returning the message keeps the JSON payload and the headers, so `replyChannel` is still set for the rest of the flow. `@Slf4j` supplies the `log` field.

At this point the payload is the JSON string produced by `ObjectToJsonTransformer`. The method does not parse it.

## 8. IntegrationConfig — JSON to object

The second transformer is also declared in [IntegrationConfig.java](src/main/java/com/spring/integration/config/IntegrationConfig.java). It runs after `receiveMessage`.

```java
@Bean
@Transformer(inputChannel = Constants.GATEWAY_CHANNEL_JSON_TO_OBJECT, outputChannel = Constants.GATEWAY_CHANNEL_JSON_TO_OBJECT_TO_RESPONSE)
public JsonToObjectTransformer jsonToObjectTransformer(){
    return new JsonToObjectTransformer(Student.class);
}
```

- Input: `gateway.channel.jsonToObject`
- Output: `gateway.channel.jsonToObject.to.response`

`JsonToObjectTransformer` is constructed with `Student.class`, so it deserializes the JSON string into a new `Student`. It uses its own Jackson mapper for that conversion. Headers from the incoming message, including `replyChannel`, are copied onto the outbound message. The payload that arrives at `processJsonToObject` is a `Student` again.

## 9. StudentService.processJsonToObject

`processJsonToObject` is the last endpoint. It is a `@ServiceActivator` on `gateway.channel.jsonToObject.to.response` and declares no output channel. The method returns `void` and sends the gateway reply itself.

1. Log `Inside processJsonToObject`.
2. Read `replyChannel` from the message headers and cast it to `MessageChannel`. That value is the temporary channel the gateway is blocked on.
3. `MessageBuilder.fromMessage(message)` builds a builder that this method never sends.
4. Log the payload, then cast it to `Student`.
5. Uppercase `course`, then uppercase `name`, on that same instance.
6. Build a new message with `MessageBuilder.withPayload(student.toString()).build()`. The payload is the Lombok `toString()`, a `String`.
7. `replyChannel.send(responseMessage)` unblocks the gateway. The gateway returns that string to the controller, and the controller writes it as `text/plain`.

------
# Run

From this directory:

```bash
mvn spring-boot:run
```

The app listens on port `8080`. Import [files/transformer.postman_collection.json](files/transformer.postman_collection.json), or call:

```bash
curl -X POST http://localhost:8080/api/v1/student -H "Content-Type: application/json" -d "{\"id\": 100, \"name\": \"John\", \"course\": \"Spring Integration\"}"
```

The console logs `Inside receiveMessage` (with the JSON message) and `Inside processJsonToObject` (with the restored `Student`). The HTTP body is the uppercased `Student` text shown in the flow section.
