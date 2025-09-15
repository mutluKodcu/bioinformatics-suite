package com.bioinformatics.suite.domain;

import javax.persistence.*;
import java.time.Instant;
import java.util.UUID;

@Entity
public class User {
    @Id
    @GeneratedValue
    private UUID id;
    private String username;
    private String email;
    private String passwordHash;
    private String roles;
    private Instant createdAt;

    // getters/setters omitted for brevity
}
