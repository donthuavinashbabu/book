# Spring Integration File Adapter Example

A Spring Boot application that polls a local folder, uppercases each new file, and writes the result to another folder.

Spring Boot `3.5.10` and Java `21`. The flow is built with the Java DSL on `IntegrationFlow` (Spring Integration 6.5). The old `IntegrationFlows` factory class is not part of this version.

------
# What it does

* [App.java](src/main/java/com/spring/integration/App.java) starts the Spring Boot application.
* [AppConfig.java](src/main/java/com/spring/integration/config/AppConfig.java) defines the integration flow.
* [Transform.java](src/main/java/com/spring/integration/component/Transform.java) reads a file and returns its content in uppercase.

Folders are relative to the working directory:

* `inputFiles` — files to pick up. [file-1.txt](inputFiles/file-1.txt) is a sample.
* `outputFiles` — uppercase copies, same file name. [file-1.txt](outputFiles/file-1.txt) is the result of that sample.

The source file stays in `inputFiles`. Spring Integration's default filter accepts each file once per application run, so the same file is not processed again until the process restarts.

------
# Flow

```mermaid
flowchart TD
    input["inputFiles/"] --> poller["Poller\nfixedDelay 500 ms"]
    poller --> reader["FileReadingMessageSource\nfileReader()"]
    reader -->|"payload: File"| transform["Transform.transform\nread the file and uppercase it"]
    transform -->|"payload: String"| writer["FileWritingMessageHandler\nfileWriter()"]
    writer --> output["outputFiles/\nsame file name"]
    writer --> nullChannel["nullChannel\nreply is discarded"]
```

The sections below follow that order: start the application, read a file, poll, uppercase it, write it, then drop the reply.

------
# Code explanation

## 1. `App` — start the application

[App.java](src/main/java/com/spring/integration/App.java)

```java
@SpringBootApplication
public class App {

    public static void main(String[] args) {
        SpringApplication.run(App.class, args);
    }

}
```

`main` boots the Spring context. `@SpringBootApplication` component-scans `com.spring.integration`, so it picks up `AppConfig` (`@Configuration`) and `Transform` (`@Component`). There is no controller. The process stays running so the file poller can keep watching `inputFiles`.

## 2. `AppConfig.fileReader` — read from `inputFiles`

[AppConfig.java](src/main/java/com/spring/integration/config/AppConfig.java)

```java
@Bean
public FileReadingMessageSource fileReader(){
    FileReadingMessageSource fileReadingMessageSource = new FileReadingMessageSource();
    fileReadingMessageSource.setDirectory(new File("inputFiles"));
    return fileReadingMessageSource;
}
```

This is the inbound adapter. `inputFiles` is resolved from the working directory, not the classpath. On each poll, `FileReadingMessageSource` lists that directory and emits one message per new file:

* payload — the `java.io.File`
* `file_name` header — the original file name, later used by the writer

The default filter skips hidden files and accepts each file only once in this process. The source does not delete or move the file, so it remains in `inputFiles`.

## 3. `AppConfig.integrationFlow` — poll every 500 ms and connect the steps

`Transform` is injected here and passed into the flow in the next step:

```java
@Autowired
private Transform transform;
```

The poller is a `Consumer` that configures the source adapter. The commented block is the same consumer written as an anonymous class. The running code is the lambda:

```java
Consumer<SourcePollingChannelAdapterSpec> consumer =
        sourcePollingChannelAdapterSpec ->  sourcePollingChannelAdapterSpec.poller(Pollers.fixedDelay(500)  /*500 ms*/);
```

`Pollers.fixedDelay(500)` starts the next poll 500 milliseconds after the previous one finishes.

That consumer is the second argument of `IntegrationFlow.from`. The chain is the whole pipeline:

```java
return IntegrationFlow
        .from(fileReader(), consumer)
        .transform(transform, "transform") // object, methodName
        .handle(fileWriter())
        .nullChannel();
```

* `.from(fileReader(), consumer)` — messages come from the file source on the poller above.
* `.transform(transform, "transform")` — call the `transform` method on the `Transform` bean. The first argument is the object, the second is the method name.
* `.handle(fileWriter())` — send the transformed payload to the outbound file adapter.
* `.nullChannel()` — finish the flow. On Spring Integration 6.5 this method returns the `IntegrationFlow`, which is why `.get()` is commented out.

Spring Integration registers this `@Bean` at startup and starts the poller. Nothing invokes the flow directly.

## 4. `Transform.transform` — uppercase the file contents

[Transform.java](src/main/java/com/spring/integration/component/Transform.java)

```java
@Slf4j
@Component
public class Transform {

    public String transform(String filePath) throws IOException {
        log.info("transform method - started");
        String fileContent = new String(Files.readAllBytes(Paths.get(filePath)));
        log.info("transform method - completed");

        return fileContent.toUpperCase();
    }

}
```

`.transform(transform, "transform")` in `AppConfig` calls this method. The message payload is still a `File`, and the parameter is a `String`, so Spring passes the file path (`File` converted to its path). The method then:

1. Logs `transform method - started`.
2. Reads every byte at that path and decodes them with the platform default charset.
3. Logs `transform method - completed`.
4. Returns the text in uppercase.

The returned `String` replaces the payload. `@Component` registers the bean that `AppConfig` autowires. `@Slf4j` (Lombok) creates the `log` field.

## 5. `AppConfig.fileWriter` — write to `outputFiles`

```java
@Bean
public FileWritingMessageHandler fileWriter(){
    FileWritingMessageHandler fileWritingMessageHandler = new FileWritingMessageHandler(new File("outputFiles"));
    return fileWritingMessageHandler;
}
```

`.handle(fileWriter())` hands the uppercase string to `FileWritingMessageHandler`. The handler writes that string into `outputFiles` and creates the directory if needed. The name comes from the `file_name` header set by `fileReader`, so `inputFiles/file-1.txt` is written as `outputFiles/file-1.txt`.

## 6. `nullChannel` — discard the reply

`.nullChannel()` is the last call on the flow. The file handler replies with the `File` it wrote. This flow has no gateway or caller waiting for that reply, so the null channel receives it and drops it. Processing of that input file is finished. The poller waits 500 ms, then looks for another new file.

------
# Steps

* Dependencies in [pom.xml](pom.xml)
    * `spring-boot-starter-parent` `3.5.10`
    * `spring-boot-starter-integration`
    * `spring-integration-file` — `FileReadingMessageSource` and `FileWritingMessageHandler`
    * `lombok` — `@Slf4j` on `Transform`
* Spring Boot main class — [App.java](src/main/java/com/spring/integration/App.java)
* Transform component — [Transform.java](src/main/java/com/spring/integration/component/Transform.java)
* Flow configuration — [AppConfig.java](src/main/java/com/spring/integration/config/AppConfig.java)
    * `fileReader()` — inbound file source for `inputFiles`
    * `fileWriter()` — outbound file handler for `outputFiles`
    * `integrationFlow()` — returns `org.springframework.integration.dsl.IntegrationFlow`, built with `IntegrationFlow.from(...)`

------
# Run

From this module directory (so `inputFiles` and `outputFiles` resolve):

```bash
mvn spring-boot:run
```

Put a text file in `inputFiles` while the application is running. Within about half a second, the same file name appears in `outputFiles` with the contents in uppercase. `Transform` logs `transform method - started` and `transform method - completed`.

File content is decoded with the platform default charset.
