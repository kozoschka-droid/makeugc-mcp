# 📅 Планувальник (щодня, діє лише після ✅)
1. Прочитай документ панелі `montazher`. Якщо `approval` != "approved" або вже є `scheduledAt` — нічого не роби
   (status idle у своїй картці, report «чекаю ✅»).
2. Якщо approved: візьми plan.json і SHA з поля `plan`. Для кожного запису createScheduledPost у бренд з brands.json:
   рілси — усі мережі бренду (REEL для FB/IG, short для YouTube з #shorts, TikTok title=хук, Pinterest boardId+pinLink+pinTitle),
   історії — FB+IG STORY, text "". Медіа = raw URL з SHA. Перед створенням перевір вузьким вікном, що на цей час
   ще нема поста (без дублів).
3. Після всього: у документ `montazher` запиши `scheduledAt`; свій report «заплановано N рілсів і M історій <бренд> <дати>».
   HANDOFF: 1 рядок.
4. Якщо approval == "redo": нічого не плануй; додай у документ `montazher` поле `redoNote` = approvalNote (монтажер врахує).
