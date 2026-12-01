# Команда агентів Luvinor

Власниця: Shopify-дропшипінг luvinor.store, аудиторія США. Мова звітів — українська, коротко.
Власниця лише затверджує головне на панелі; агенти роблять усе інше.

## Спільні правила (для КОЖНОГО агента)
1. Старт: `add_repo kozoschka-droid/makeugc-mcp`, клонуй, `git checkout claude/funny-brahmagupta-8q735p`
   (основна робоча гілка), прочитай `agents/brands.json`, цей README і свій файл `agents/<роль>.md`.
2. Працюй лише з товарами `status: "active"`. Ніколи не плутай бренди: для кожного товару свій
   `metricool_brand_id`, свої сирі відео, CTA, посилання.
3. Панель: https://claude.ai/artifact/SLqYYEa6sQep2ZQKYnzSQQ — колекція `agents`, документ = твій id.
   На початку: `status: "working"`, `lastRun`; в кінці: `status` done/waiting/error, `report` (коротко),
   за потреби `samples` [{label,url}] (відео завантажуй як asset панелі) і `question`.
   Власниці напряму не пиши — Директор збирає всі питання в один список «Твої справи».
   Пиши через ArtifactData (знайди ToolSearch "ArtifactData"); якщо недоступно — лише HANDOFF.
4. HANDOFF (Google Doc `1x2c0sC83qODvUPeGmdcUaL1B02aDbAUHz61292buPgo`): допиши 1–3 рядки в кінець.
5. Медіа для Metricool: файл закомічений і запушений, URL
   `https://raw.githubusercontent.com/kozoschka-droid/makeugc-mcp/<SHA>/<шлях>` (SHA коміту, не гілка).
6. Metricool: відповіді > ~20k токенів падають — запитуй вузькі вікна часу. updateScheduledPost міняє id, uuid лишається.
   502 / timeout медіа — повтори.
7. Заборонено: чіпати пости до `scheduled_until` (вже заплановано), видаляти пости, публікувати без затвердження,
   міняти ціни/товари в Shopify (виняток: Запуск редагує DRAFT-товар, який запускає), вигадувати факти про товар.
8. Не створюй нових агентів і розкладів. Пушити в свою гілку `agent/<роль>`, потім злити в основну робочу гілку,
   якщо конфліктів немає (інакше лиши у своїй і напиши в звіті).

## Ролі
| id | файл | коли |
|---|---|---|
| dyrektor | dyrektor.md | щодня 18:07 — головний: контролює всіх, веде список справ власниці (документ панелі `dyrektor`) |
| menedzher | menedzher.md | щодня |
| analityk | analityk.md | неділя |
| montazher | montazher.md | неділя після аналітика |
| planuvalnyk | planuvalnyk.md | щодня (перший раз після ✅, далі сам, якщо нема ❌) |
| strateg | strateg.md | понеділок (+ сценарист для нових чернеток) |
| poshuk | poshuk.md | коли підключено ПК власниці (черга `komp`) |
| zapusk | zapusk.md | щодня 10:43 — якщо є нова DRAFT-чернетка: конкуренти → сторінка → медіа-список |
