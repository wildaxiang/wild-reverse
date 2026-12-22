def shipping(amount):
    return 0 if amount >= 50 else 6


def total(price, discount):
    subtotal = price - discount
    return subtotal + shipping(subtotal)


if __name__ == "__main__":
    try:
        price = int(input("商品原价（整数元）："))
        discount = int(input("优惠金额（没有则填 0）："))
    except ValueError:
        raise SystemExit("请输入整数。")
    if not 0 <= discount < price:
        raise SystemExit("优惠金额不能为负，且必须小于商品原价。")
    print(f"应付 {total(price, discount)} 元")
