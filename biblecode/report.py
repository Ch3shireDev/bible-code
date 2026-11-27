def fmt(x) -> str:
    """Liczby po polsku: 137 038, 0,10."""
    if isinstance(x, int) or float(x).is_integer() and abs(x) >= 100:
        return f"{int(x):,}".replace(",", " ")
    if abs(x) >= 100:
        return f"{x:,.0f}".replace(",", " ")
    return f"{x:.2f}".replace(".", ",")
