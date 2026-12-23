package com.nexusflow.catalog;

import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.time.Instant;
import java.util.List;
import java.util.Map;

@SpringBootApplication
public class CatalogServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(CatalogServiceApplication.class, args);
    }

    @RestController
    @RequestMapping("/api/v1/catalog")
    static class CatalogController {

        @Value("${nexus.instance-id:catalog-01}")
        private String instanceId;

        @Value("${server.port:8083}")
        private int port;

        @GetMapping
        public Map<String, Object> listProducts(HttpServletRequest req) {
            return Map.of(
                    "service", "catalog-service",
                    "instance", instanceId,
                    "port", port,
                    "ts", Instant.now().toString(),
                    "scheme_seen_by_spring", req.getScheme(),
                    "request_id", String.valueOf(req.getHeader("X-Request-ID")),
                    "products", List.of(
                            Map.of("sku", "NF-CORE", "name", "NexusFlow Core SaaS"),
                            Map.of("sku", "NF-AI", "name", "NexusFlow AI Ops Pack")
                    )
            );
        }
    }
}
