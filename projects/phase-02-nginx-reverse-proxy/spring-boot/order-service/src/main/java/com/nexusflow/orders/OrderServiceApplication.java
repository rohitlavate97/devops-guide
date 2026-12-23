package com.nexusflow.orders;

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
public class OrderServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(OrderServiceApplication.class, args);
    }

    @RestController
    @RequestMapping("/api/v1/orders")
    static class OrderController {

        @Value("${nexus.instance-id:order-01}")
        private String instanceId;

        @Value("${server.port:8081}")
        private int port;

        @GetMapping
        public Map<String, Object> listOrders(HttpServletRequest req) {
            return Map.of(
                    "service", "order-service",
                    "instance", instanceId,
                    "port", port,
                    "ts", Instant.now().toString(),
                    "scheme_seen_by_spring", req.getScheme(),
                    "is_secure", req.isSecure(),
                    "client_ip", req.getRemoteAddr(),
                    "request_id", String.valueOf(req.getHeader("X-Request-ID")),
                    "orders", List.of(
                            Map.of("id", "ORD-1001", "status", "PAID", "total_usd", 149.00),
                            Map.of("id", "ORD-1002", "status", "SHIPPED", "total_usd", 89.50)
                    )
            );
        }
    }
}
