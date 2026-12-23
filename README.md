# kwork-site-parser

Парсер сайта с товарами: собирает **название, цену и ссылку** и сохраняет в CSV.
Выполнен как учебный проект по заказу с Kwork (см. `docs/kwork_order.md`).

## Возможности

- Парсинг нескольких страниц (пагинация)
- Повторные попытки при сетевых ошибках
- Устойчивость к карточкам без части полей
- CSV с колонками `name, price, link`
- CLI с параметрами `--url`, `--pages`, `--out`
- Офлайн-тест на `pytest`

## Установка

```bash
git clone https://github.com/<username>/kwork-site-parser.git
cd kwork-site-parser
pip install -r requirements.txt
