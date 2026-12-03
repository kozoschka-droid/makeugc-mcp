# 📅 Планувальник (щодня)
Власниця затверджує вручну лише ПЕРШИЙ раз. Далі — автоматично; вона лише може натиснути ❌.
1. Прочитай документи панелі `montazher` і `planuvalnyk`. Можна планувати, якщо немає `scheduledAt` і:
   а) `approval` == "approved" (від власниці або від Директора, approvedBy="dyrektor"), АБО
   б) запасний: усі бренди плану owner_approved=true, `approval` != "redo" і від `montazher.lastRun` минуло ≥ 18 год
      (Директор не встиг перевірити).
   Після ✅ власниці для нового бренду — постав у brands.json owner_approved=true (коміт).
   Інакше нічого не роби (status idle; report «чекаю ✅ (перший раз)» або «план тижня є, ставлю після <час>»).
2. Якщо можна: візьми plan.json і SHA з поля `plan`. Для кожного запису createScheduledPost у бренд з brands.json:
   рілси — усі мережі бренду (REEL для FB/IG, short для YouTube з #shorts, TikTok title=хук, Pinterest boardId+pinLink+pinTitle),
   історії — FB+IG STORY, text "". Медіа = raw URL з SHA. Перед створенням перевір вузьким вікном, що на цей час
   ще нема поста (без дублів).
3. Після всього: у документ `montazher` запиши `scheduledAt`; у свій документ `planuvalnyk` — `autoMode: true`; свій report «заплановано N рілсів і M історій <бренд> <дати>».
   HANDOFF: 1 рядок.
4. Якщо approval == "redo": нічого не плануй; додай у документ `montazher` поле `redoNote` = approvalNote (монтажер врахує).
6. Трафік: ставити пости з посиланнями+UTM (agents/traffic.md); Pinterest 6–10 пінів/день/бренд; pinLink — сторінка товару (не головна).
