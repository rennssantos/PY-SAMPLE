try:
    from pyscript import when
    from js import document
except ModuleNotFoundError:
    def when(*args, **kwargs):
        def decorator(func):
            return func
        return decorator

    class _FallbackDocument:
        @staticmethod
        def querySelectorAll(selector):
            return []

        @staticmethod
        def getElementById(element_id):
            return type("Element", (), {"innerText": ""})()

    document = _FallbackDocument()

@when("click", "#calc-btn")
def calculate_receipt(_event):
    checkboxes = document.querySelectorAll('.item')
    subtotal = 0.0

    for cb in checkboxes:
        if cb.checked:
            subtotal += float(cb.value)

    vat = subtotal * 0.12
    total = subtotal + vat

    document.getElementById('subtotal').innerText = f"₱{subtotal:.2f}"
    document.getElementById('vat').innerText = f"₱{vat:.2f}"
    document.getElementById('total').innerText = f"₱{total:.2f}"