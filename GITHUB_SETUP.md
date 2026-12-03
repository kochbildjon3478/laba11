# GitHub workflow для laba11

Репозиторий уже создан: https://github.com/kochbildjon3478/laba11

Для Git Flow создайте ветку `develop` и две feature-ветки:

```bash
git checkout -b develop
git push -u origin develop

git checkout -b feature/streamer-class
git add .
git commit -m "Добавил класс Streamer (#1)"
git push -u origin feature/streamer-class

git checkout develop
git checkout -b feature/streamer-stats
git add .
git commit -m "Добавил функции статистики (#2)"
git push -u origin feature/streamer-stats
```

На GitHub:
1. Создайте два Issues по шаблонам в `.github/ISSUE_TEMPLATE/`.
2. Откройте PR каждой feature-ветки в `develop`. В описании укажите `Closes #1` / `Closes #2` (подставьте реальные номера Issues).
3. После слияния откройте PR `develop` → `main`.
4. Проверьте вкладку Actions: workflow должен завершиться успешно.

Номера Issues и PR назначаются GitHub после создания.
