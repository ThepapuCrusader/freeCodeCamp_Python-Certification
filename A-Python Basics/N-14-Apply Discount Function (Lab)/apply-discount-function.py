def apply_discount(price, discount):
    if not isinstance(price, (int,float)):
        return 'The price should be a number'
    elif not isinstance(discount, (int,float)):
        return 'The discount should be a number'

    if price <= 0:
        return 'The price should be greater than 0'
    elif discount > 100 or discount < 0:
        return 'The discount should be between 0 and 100'

    final_price = price - (price*discount/100)
    return final_price

apply_discount(100, 20)
