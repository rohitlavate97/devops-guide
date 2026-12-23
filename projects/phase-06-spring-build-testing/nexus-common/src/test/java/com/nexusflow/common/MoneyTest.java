package com.nexusflow.common;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class MoneyTest {
    @Test
    void addsSameCurrencyWithScale() {
        Money total = Money.of("10.10", "usd").add(Money.of("5.255", "USD"));
        assertEquals(Money.of("15.36", "USD"), total);
    }

    @Test
    void rejectsCurrencyMismatch() {
        assertThrows(IllegalArgumentException.class,
                () -> Money.of("10.00", "USD").add(Money.of("10.00", "EUR")));
    }
}
