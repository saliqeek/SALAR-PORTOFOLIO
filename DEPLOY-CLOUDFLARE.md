# راه‌اندازی روی گیت‌هاب و کلودفلر

سایت بدون هیچ تغییری در محتوا و طراحی، فقط با فایل‌های تنظیمات برای Cloudflare Pages آماده شده است.

فایل‌های اضافه‌شده:

| فایل | کار |
|---|---|
| `scripts/build_cloudflare.mjs` | فایل‌های لازم سایت را در پوشهٔ `dist/` کپی می‌کند |
| `_headers` | هدرهای امنیتی و کش را روی Cloudflare تنظیم می‌کند |
| `wrangler.toml` | خروجی Cloudflare Pages را روی `dist` تنظیم می‌کند |
| `.github/workflows/ci.yml` | بعد از هر push تست‌های سایت را اجرا می‌کند |
| `.github/workflows/deploy-cloudflare.yml` | بعد از هر push روی شاخهٔ `main` سایت را روی Cloudflare دیپلوی می‌کند |

## روش ۱ — اتصال مستقیم Cloudflare Pages به گیت‌هاب (ساده‌ترین)

1. در گیت‌هاب یک مخزن جدید بسازید و کد پوشهٔ `salar-portfolio` را push کنید:

   ```bash
   cd salar-portfolio
   git init -b main
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/USERNAME/REPO.git
   git push -u origin main
   ```

2. در داشبورد Cloudflare وارد **Workers & Pages** شوید و **Create → Pages → Connect to Git** را بزنید.
3. مخزن را انتخاب کنید و این تنظیمات را بگذارید:
   - Framework preset: `None`
   - Build command: `node scripts/build_cloudflare.mjs`
   - Build output directory: `dist`
4. **Save and Deploy** را بزنید.

بعد از آن، هر push روی شاخهٔ `main` خودکار دیپلوی می‌شود. آدرس‌ها:

- `/` → صفحهٔ فارسی
- `/en/` → صفحهٔ انگلیسی
- `/admin/` و `/en/admin/` → پنل مدیریت

## روش ۲ — دیپلوی با GitHub Actions

فایل `.github/workflows/deploy-cloudflare.yml` سایت را با Wrangler روی Cloudflare می‌فرستد.

1. یک پروژهٔ Pages به نام `salar-portfolio` در Cloudflare بسازید (یا نام را در فایل ورک‌فلو عوض کنید).
2. در گیت‌هاب وارد **Settings → Secrets and variables → Actions** شوید و این دو Secret را بسازید:
   - `CLOUDFLARE_API_TOKEN` — توکن با دسترسی **Cloudflare Pages: Edit**
   - `CLOUDFLARE_ACCOUNT_ID` — شناسهٔ حساب Cloudflare
3. تغییرات را روی شاخهٔ `main` push کنید.

## اجرای محلی

```bash
node scripts/build_cloudflare.mjs
npx wrangler pages dev dist
```

## دامنهٔ سفارشی

بعد از دیپلوی، در Cloudflare Pages وارد **Custom domains** شوید و دامنه را وصل کنید.
متن‌های SEO فایل‌های HTML به آدرس `https://salarhavizari.com` اشاره می‌کنند؛ اگر دامنهٔ دیگری می‌خواهید، باید همان آدرس‌ها را در HTML عوض کنید (در این آماده‌سازی تغییر داده نشده‌اند).
