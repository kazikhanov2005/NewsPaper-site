from django import template


register = template.Library()

CURRENCIES_SYMBOLS = {
   'rub': 'Р',
   'usd': '$',
}


@register.filter()
def currency(value, code='rub'):
   """
   value: значение, к которому нужно применить фильтр
   """
   # Возвращаемое функцией значение подставится в шаблон.
   postfix = CURRENCIES_SYMBOLS[code]
   return f'{value} {postfix}'

@register.filter()
def edit_bad_word(text):
   if 'редиска' in text.lower():
      text = text.replace('едиска', '*' * len('редиска'))
   return text
