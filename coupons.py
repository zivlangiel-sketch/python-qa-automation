def validate_coupon(coupon):
    req_fields = ["active", "discount", "code"]
    for field in req_fields:
        if field not in coupon:
            return False
    code = coupon["code"]
    if type(code) != str or code.strip() == "":
        return False
    discount = coupon["discount"]
    if type(discount) != int or discount < 1 or discount > 50:
        return False
    active = coupon["active"]
    if type(active) != bool:
        return False
    if active == True and discount > 30:
        return False

    return True