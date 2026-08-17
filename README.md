# Selenium Homework-3

**Sayt:** [anarabbas.com/labs/auto-lab](https://anarabbas.com/labs/auto-lab)  
**Avtomatlaşdırılan bölmələr:** Text Box · Buttons

## Layihə strukturu

```
selenium-homework-3/
├── conftest.py              # pytest fixture — Chrome driver quraşdırılması
├── requirements.txt         # Lazımi paketlər
├── pages/
│   └── auto_lab_page.py     # Page Object Model — bütün locatorlar burada
└── tests/
    ├── test_text_box.py     # Text Box testləri (5 test)
    └── test_buttons.py      # Buttons testləri (7 test)
```

## Quraşdırma

```bash
pip install -r requirements.txt
```

## Testləri işlətmək

```bash
# Bütün testlər
pytest tests/ -v

# Yalnız Text Box
pytest tests/test_text_box.py -v

# Yalnız Buttons
pytest tests/test_buttons.py -v
```

## Locatorlar

| Element | Locator növü | Kod |
|---|---|---|
| Full Name | ID | `By.id("fullName")` |
| Email | ID | `By.id("userEmail")` |
| Password | ID | `By.id("passField")` |
| Primary Click | XPath | `//button[normalize-space()='Primary Click']` |
| Double Click | XPath | `//button[normalize-space()='Double Click']` |
| Right Click | XPath | `//button[normalize-space()='Right Click']` |
| Disabled | CSS | `button[disabled]` |
