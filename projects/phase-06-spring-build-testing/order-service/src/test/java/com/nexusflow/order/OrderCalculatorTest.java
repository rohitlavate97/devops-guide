package com.nexusflow.order;

import com.nexusflow.common.Money;
import org.junit.jupiter.api.Test;
import java.math.BigDecimal;
import java.util.List;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class OrderCalculatorTest {
    @Test
    void calculatesSubtotalPlusTax() {
        Money total = OrderCalculator.computeTotal(
                List.of(Money.of("100.00", "USD"), Money.of("50.00", "USD")),
                new BigDecimal("0.10"));
        assertEquals(Money.of("165.00", "USD"), total);
    }

    @Test
    void rejectsEmptyOrder() {
        assertThrows(IllegalArgumentException.class,
                () -> OrderCalculator.computeTotal(List.of(), BigDecimal.ZERO));
    }
}
