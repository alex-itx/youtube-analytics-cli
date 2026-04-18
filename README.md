# YouTube Analytics CLI

CLI-приложение для построения отчётов по CSV-файлам с метриками YouTube-видео.

Сейчас реализован отчёт `clickbait`, который показывает видео с высокой кликабельностью и низким удержанием.

Видео попадает в отчёт, если одновременно выполняются условия:
- `ctr > 15`
- `retention_rate < 40`

Отчёт строится по всем файлам, переданным в параметр `--files`, и сортируется по убыванию `ctr`.

## Пример запуска

```bash
python3 main.py --files examples/stats1.csv examples/stats2.csv --report clickbait
```
![CLI output](docs/clickbait-report.png)