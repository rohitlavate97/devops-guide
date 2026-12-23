package com.nexusflow.catalog;

import com.nexusflow.common.Money;
import java.math.BigDecimal;

/** Catalog pricing helper demonstrating multi-module consumption of nexus-common. */
public final class CatalogPricing {
    private CatalogPricing() {}

    public static Money applyDiscount(Money base, BigDecimal pct) {
        if (pct.compareTo(BigDecimal.ZERO) < 0 || pct.compareTo(new BigDecimal("0.90")) > 0) {
            throw new IllegalArgumentException("discount must be between 0.00 and 0.90");
        }
        BigDecimal factor = BigDecimal.ONE.subtract(pct);
        return new Money(base.amount().multiply(factor), base.currency());
    }
}
