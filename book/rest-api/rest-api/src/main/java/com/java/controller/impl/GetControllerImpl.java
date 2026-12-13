package com.java.controller.impl;


import com.fasterxml.jackson.databind.ser.FilterProvider;
import com.fasterxml.jackson.databind.ser.impl.SimpleBeanPropertyFilter;
import com.fasterxml.jackson.databind.ser.impl.SimpleFilterProvider;
import com.github.javafaker.Faker;
import com.java.controller.GetController;
import com.java.model.Student;
import com.java.model.User;
import com.java.service.StudentService;
import com.java.service.UserService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springdoc.core.converters.models.Pageable;
import org.springframework.http.ResponseEntity;
import org.springframework.http.converter.json.MappingJacksonValue;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@Slf4j
@RequiredArgsConstructor
@RestController
public class GetControllerImpl implements GetController {

    private final StudentService studentService;
    private final UserService userService;

    private static final Faker FAKER = Faker.instance();
    private static final String KLASS_NAME = GetControllerImpl.class.getName();

    private static String currentMethod() {
        return StackWalker.getInstance()
                .walk(frames -> frames.skip(1).findFirst())
                .map(StackWalker.StackFrame::getMethodName)
                .orElse("unknown");
    }

    @Override
    public String helloWorld() {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        String character = FAKER.harryPotter().character();
        log.info("Completed {}.{}", KLASS_NAME, method);
        return character;
    }

    @Override
    public Student studentsV1() {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        Student student = studentService.getStudent();
        log.info("Completed {}.{}", KLASS_NAME, method);
        return student;
    }

    @Override
    public ResponseEntity<Student> studentsV2() {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        ResponseEntity<Student> response = ResponseEntity.ok(studentService.getStudent());
        log.info("Completed {}.{}", KLASS_NAME, method);
        return response;
    }

    @Override
    public List<Student> studentsV3() {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        List<Student> students = studentService.getStudents();
        log.info("Completed {}.{}", KLASS_NAME, method);
        return students;
    }

    @Override
    public Student studentsV4(String name, String book) {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        Student student = studentService.buildStudent(name, book);
        log.info("Completed {}.{}", KLASS_NAME, method);
        return student;
    }

    @Override
    public Student studentsV5(String name, String book) {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        Student student = studentService.buildStudent(name, book);
        log.info("Completed {}.{}", KLASS_NAME, method);
        return student;
    }

    @Override
    public Student studentsV6(String name, String book) {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        Student student = studentService.buildStudent(name, book);
        log.info("Completed {}.{}", KLASS_NAME, method);
        return student;
    }

    @Override
    public List<Student> studentsV7(Pageable pageable) {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        List<Student> students = studentService.getStudents(pageable);
        log.info("Completed {}.{}", KLASS_NAME, method);
        return students;
    }

    @Override
    public MappingJacksonValue users1() {
        String method = currentMethod();
        log.info("Started {}.{}", KLASS_NAME, method);
        final String jsonFilterName = "StudentPropertyFilter";

        List<User> users = userService.findAllUsers();
        MappingJacksonValue mappingJacksonValue = new MappingJacksonValue(users);
        SimpleBeanPropertyFilter simpleBeanPropertyFilter = SimpleBeanPropertyFilter.filterOutAllExcept("username", "firstName", "lastName");
        FilterProvider filterProvider = new SimpleFilterProvider().addFilter(jsonFilterName, simpleBeanPropertyFilter);
        mappingJacksonValue.setFilters(filterProvider);

        log.info("Completed {}.{}", KLASS_NAME, method);
        return mappingJacksonValue;
    }

}
