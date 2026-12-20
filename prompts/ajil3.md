# Ажил 3 — self-healing локатор (AI-ийн түүхий гаралт)

Огноо: 2026-12-20
AI: Claude (claude.ai-ийн Claude Code сесс; тохируулсан загвар: claude-sonnet-5-5)

## Prompt

Playwright тестийн `#loginBtn` локатор эвдэрсэн. Доорх нь demo-v2.html-ийн DOM. "Нэвтрэх" товчийг дарах шинэ локатор санал болго, итгэлцлийн үндэслэлээ тайлбарла.

~~~html
<header><h1>Тавтай морил</h1></header>
<main>
  <form class="auth-form">
    <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
    <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
    <button class="btn btn-primary" type="submit">Нэвтрэх</button>
  </form>
</main>
~~~

## AI-ийн хариулт

Эвдэрсэн: #loginBtn — v2-д id байхгүй.

1. Санал болгох локатор: `form.auth-form button[type="submit"]` — итгэлцэл ~85%. Үндэслэл: form-ийн бүтцийн класс + submit төрөл; нэг form-д ганц submit товч байна.
2. `button.btn.btn-primary` — итгэлцэл ~65%. Зөвхөн стилийн класс тул дизайн солигдоход эвдэрнэ.
3. `getByRole('button', { name: 'Нэвтрэх' })` — итгэлцэл ~95%. Хэрэглэгчийн харж буй дүр + нэр дээр суурилсан.
