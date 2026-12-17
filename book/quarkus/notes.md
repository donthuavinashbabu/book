# Quarkus
------
# What is Quarkus
Quarkus is supersonic subatomic Java. It is Kubernetes native.
* Created in late 2018
* Open source
* Backed by Red Hat
* Good for microservices, functions, serverless, and reactive systems
* https://quarkus.io
------
# Extensions
* Very small core
* Example extensions
	* Eclipse Vert.x
	* Eclipse MicroProfile
	* Spring
	* Hibernate
	* RESTEasy
	* Apache Camel
	* Kubernetes
	* OpenShift
	* Jaeger
	* Prometheus
	* Apache Kafka
	* Netty
------
# Boot up time
* Java - 9.5S
* Quarkus + HotSpot (JIT - Just In Time) - 0.75S
* Quarkus + GraalVM (AOT - Ahead of Time) - 0.014S
------
# Memory
* Java - 140 MB
* Quarkus + HotSpot (JIT) - 77 MB
* Quarkus + GraalVM (AOT) - 19 MB
------
# GraalVM
GraalVM is an extension to the JVM (Java Virtual Machine).
* https://www.graalvm.org
* Comes as a separate bundle, so it needs to be installed
* Used to create native binaries
	* Static analysis of code
	* AOT compilation
------
# Build tools
* Supports Gradle and Maven
------
# Requirements
* JDK (Java Development Kit)
* GraalVM
* Maven
* Docker
* IDE (IntelliJ, VS Code)
------
# Commands
* Install GraalVM, then check the version from the bin folder
```
./native-image --version
```
* Create an application with the Quarkus Maven plugin
```
mvn io.quarkus.platform:quarkus-maven-plugin:3.15.1:create -DprojectGroupId=org.acme -DprojectArtifactId=quarkus-hello -DclassName="org.acme.GreetingResource" -Dpath="/hello"
```
* Run the application in dev mode
```
mvn quarkus:dev
```
* Run tests
```
mvn test
```
* Package an uber-jar
```
mvn package -Dquarkus.package.type=uber-jar
```
* Package a native binary
```
mvn package -Pnative
```
* Create an application with the RESTEasy JSON-B extension. See https://github.com/agoncal/agoncal-course-quarkus-starting/blob/master/bootstrap.sh
```
mvn io.quarkus.platform:quarkus-maven-plugin:3.15.1:create -DprojectGroupId=org.acme -DprojectArtifactId=quarkus-hello -DclassName="org.acme.GreetingResource" -Dpath="/hello" -Dextensions="resteasy-jsonb"
```
------
# Other ways to create a project
* Online, similar to Spring Initializr - https://code.quarkus.io
* JHipster - www.jhipster.tech
------
# Dependencies
* `io.quarkus:quarkus-arc` - dependency injection extension in Quarkus
* `io.quarkus:quarkus-junit`
* `io.rest-assured:rest-assured`
------
# Tests
* `@QuarkusTest` - makes tests Quarkus tests
