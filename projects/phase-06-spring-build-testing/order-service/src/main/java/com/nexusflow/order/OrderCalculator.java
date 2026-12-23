package com.nexusflow.order;

import com.nexusflow.common.Money;
import java.math.BigDecimal;
import java.util.List;

/** Pure domain calculator tested cleanly in isolation (Surefire unit tests). */
public final class OrderCalculator {
    private OrderCalculator() {}

    public static Money computeTotal(List<Money> items, BigDecimal taxRate) {
        if (items.isEmpty()) {
            throw new IllegalArgumentException("order must contain at least one item");
        }
        Money subtotal = items.get(0);
        for (int i = 1; i < items.size(); i++) {
            subtotal = subtotal.add(items.get(i));
        }
        BigDecimal tax = subtotal.amount().multiply(taxRate);
        return new Money(subtotal.amount().add(tax), subtotal.currency());
    }
}
