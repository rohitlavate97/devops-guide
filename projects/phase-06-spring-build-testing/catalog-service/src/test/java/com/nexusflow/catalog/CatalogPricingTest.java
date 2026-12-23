package com.nexusflow.catalog;

import com.nexusflow.common.Money;
import org.junit.jupiter.api.Test;
import java.math.BigDecimal;
import static org.junit.jupiter.api.Assertions.assertEquals;

class CatalogPricingTest {
    @Test
    void appliesTwentyPercentDiscount() {
        Money discounted = CatalogPricing.applyDiscount(Money.of("100.00", "USD"), new BigDecimal("0.20"));
        assertEquals(Money.of("80.00", "USD"), discounted);
    }
}
