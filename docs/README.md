# COVID Dashboard (GitHub Pages)

Статический дашборд без Power BI: Chart.js + JSON из `data/dashboard/`.

## Публикация

1. В репозитории на GitHub: **Settings → Pages**
2. **Source:** Deploy from a branch
3. **Branch:** `main` (или `master`), папка **`/docs`**
4. Сохранить — сайт будет по адресу `https://<user>.github.io/<repo>/`

## Обновление данных

После изменения CSV в `data/dashboard/`:

```bash
python docs/build_data.py
git add docs/dashboard-data.json docs/index.html
git commit -m "Update dashboard data"
git push
```

## Локальный просмотр

```bash
python docs/build_data.py
cd docs && python -m http.server 8080
```

Откройте http://localhost:8080/
