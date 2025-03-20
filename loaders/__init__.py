import six

if six.PY2:
    from errenteria_budget_loader import ErrenteriaBudgetLoader
else:
    from .errenteria_budget_loader import ErrenteriaBudgetLoader
