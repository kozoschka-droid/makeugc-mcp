# 🤖 Агенти Claude 2 (другий акаунт власниці) — створено 03.12.2026

Панель: https://claude.ai/artifact/XnZhhUCWx8etSbhnWanU3H (slug f94ec857-1c80-4f55-bb47-eb5ace806bc8, акаунт 2).
Поле «Список завдань» (🎤 диктування) → вибір агента → «Запустити» = `fire_trigger` (конектор Claude Code Remote) з текстом
«СПИСОК ЗАВДАНЬ ВІД ВЛАСНИЦІ: …». Агенти працюють ЛИШЕ так — розкладів за часом немає (poke-only, нова сесія на кожен запуск).

| id (db agents2/<id>) | агент | розклад | промпт |
|---|---|---|---|
| doslidnyk | Дослідник товарів | trig_01TLiJtZLsuePFrteTRx9TRA | prompt_doslidnyk.txt |
| analityk | Аналітик | trig_016qZgKS96uQ22XR1Zv7an1y | prompt_analityk.txt |
| scenaryst | Сценарист і стратег | trig_01FqQoqaUtuqmvEm91ohHnqS | prompt_scenaryst.txt |
| zapusk | Запуск товару | trig_01XqELsTmR2D1skRhWjZkL2s | prompt_zapusk.txt |
| pk | Агент на ПК | trig_014qXxfPpGx5D3JUhPAYqz5y | prompt_pk.txt |

Картка агента (db, колекція agents2): status idle/queued/working/done/waiting/error, report, question, links[{label,url}], lastRun, lastTask, triggerId.
Журнал запусків: колекція runs {agent, task, at, ok}.
Правила: не монтує, не планує в Metricool (Claude 1), нічого не видаляє, Shopify — лише пропозиції. Результат → «СПІЛЬНИЙ СПИСОК» (⭕→🔵→✅), 1–3 рядки HANDOFF, коміт у claude/funny-brahmagupta-8q735p.

⚠️ Конектори: у цьому акаунті розклади створені без конекторів (API не дозволяє). Власниця додає їх у claude.ai → Routines → кожен «Claude 2 · …» → Connectors:
Дослідник — Google Sheets, Google Drive, Apify; Аналітик — Shopify, Metricool, Google Docs; Сценарист — Shopify, Google Docs, Drive;
Запуск — Shopify, Google Docs, Drive; Агент на ПК — Google Docs, Drive. Усім — Google Docs (СПИСОК/HANDOFF).
Доступ акаунта 2 до Google Docs HANDOFF і СПИСОК вже є (перевірено 03.12).
