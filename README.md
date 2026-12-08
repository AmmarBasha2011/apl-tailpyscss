# مكتبة tailpyscss للغة APL

مكتبة tailpyscss للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tailpyscss`.

## التثبيت

```
عمار مكتبة تحميل tailpyscss
```

أو من داخل مشروعك:

```apl
استورد tailpyscss
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tailpyscss`، فلازم تكون متسطبة:

```
pip install tailpyscss
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 61، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيلبيسكس_بويلدير_كومبيل_سكس` | `tailpyscss.builder.compile_scss` | دالة |
| `تيلبيسكس_جينيراتور_جينيرات_وتيليتيس` | `tailpyscss.generator.generate_utilities` | دالة |
| `تيلبيسكس_جينيراتورس_أساس_وتيليتي_جينيراتور` | `tailpyscss.generators.base.UtilityGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_أساس_وتيليتي_جينيراتور_جينيرات` | `tailpyscss.generators.base.UtilityGenerator.generate` | دالة |
| `تيلبيسكس_جينيراتورس_بورديرس_بورديرس_جينيراتور` | `tailpyscss.generators.borders.BordersGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_بورديرس_بورديرس_جينيراتور_جينيرات` | `tailpyscss.generators.borders.BordersGenerator.generate` | دالة |
| `تيلبيسكس_جينيراتورس_تيبوجرافي_تيبوجرافي_جينيراتور` | `tailpyscss.generators.typography.TypographyGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_تيبوجرافي_تيبوجرافي_جينيراتور_جينيرات` | `tailpyscss.generators.typography.TypographyGenerator.generate` | دالة |
| `تيلبيسكس_جينيراتورس_سباسينج_سباسينج_جينيراتور` | `tailpyscss.generators.spacing.SpacingGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_سباسينج_سباسينج_جينيراتور_جينيرات` | `tailpyscss.generators.spacing.SpacingGenerator.generate` | دالة |
| `تيلبيسكس_جينيراتورس_كولورس_كولور_جينيراتور` | `tailpyscss.generators.colors.ColorGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_كولورس_كولور_جينيراتور_جينيرات` | `tailpyscss.generators.colors.ColorGenerator.generate` | دالة |
| `تيلبيسكس_جينيراتورس_لياوت_لياوت_جينيراتور` | `tailpyscss.generators.layout.LayoutGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_لياوت_لياوت_جينيراتور_جينيرات` | `tailpyscss.generators.layout.LayoutGenerator.generate` | دالة |
| `تيلبيسكس_جينيراتورس_يفيكتس_يفيكتس_جينيراتور` | `tailpyscss.generators.effects.EffectsGenerator` | دالة |
| `تيلبيسكس_جينيراتورس_يفيكتس_يفيكتس_جينيراتور_جينيرات` | `tailpyscss.generators.effects.EffectsGenerator.generate` | دالة |
| `تيلبيسكس_سكانير_كونتيكست_سكانير` | `tailpyscss.scanner.ContextScanner` | دالة |
| `تيلبيسكس_سكانير_كونتيكست_سكانير_سكان` | `tailpyscss.scanner.ContextScanner.scan` | دالة |
| `تيلبيسكس_سكانير_كونتيكست_سكانير_سكان_ملف` | `tailpyscss.scanner.ContextScanner.scan_file` | دالة |
| `تيلبيسكس_كلي_كور_إعداد_حمّل_إعداد` | `tailpyscss.cli.core.config.load_config` | دالة |
| `تيلبيسكس_كلي_كور_إعداد_سانيتيز_إعداد` | `tailpyscss.cli.core.config.sanitize_config` | دالة |
| `تيلبيسكس_كلي_كور_بريدج_جينيرات_ثيم_بريدج` | `tailpyscss.cli.core.bridge.generate_theme_bridge` | دالة |
| `تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_جلب_إعداد_هاش` | `tailpyscss.cli.core.cache.get_config_hash` | دالة |
| `تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_حمّل_ذاكرة_مؤقتة` | `tailpyscss.cli.core.cache.load_cache` | دالة |
| `تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_ساف_ذاكرة_مؤقتة` | `tailpyscss.cli.core.cache.save_cache` | دالة |
| `تيلبيسكس_كلي_كور_سيكوريتي_سانيتيز_كس_قيمة` | `tailpyscss.cli.core.security.sanitize_css_value` | دالة |
| `تيلبيسكس_كلي_كوماندس_بويلد_بويلد_بروجيكت` | `tailpyscss.cli.commands.build.build_project` | دالة |
| `تيلبيسكس_كلي_كوماندس_واتش_واتش_بروجيكت` | `tailpyscss.cli.commands.watch.watch_project` | دالة |
| `تيلبيسكس_كلي_كوماندس_ينيت_ينيت_بروجيكت` | `tailpyscss.cli.commands.init.init_project` | دالة |
| `تيلبيسكس_وي_شورتكوتس_افاتار` | `tailpyscss.ui.shortcuts.Avatar` | دالة |
| `تيلبيسكس_وي_شورتكوتس_اكورديون` | `tailpyscss.ui.shortcuts.Accordion` | دالة |
| `تيلبيسكس_وي_شورتكوتس_اليرت` | `tailpyscss.ui.shortcuts.Alert` | دالة |
| `تيلبيسكس_وي_شورتكوتس_باجيناتيون` | `tailpyscss.ui.shortcuts.Pagination` | دالة |
| `تيلبيسكس_وي_شورتكوتس_بادج` | `tailpyscss.ui.shortcuts.Badge` | دالة |
| `تيلبيسكس_وي_شورتكوتس_بروجريس` | `tailpyscss.ui.shortcuts.Progress` | دالة |
| `تيلبيسكس_وي_شورتكوتس_بريدكرومب` | `tailpyscss.ui.shortcuts.Breadcrumb` | دالة |
| `تيلبيسكس_وي_شورتكوتس_بوبوفير` | `tailpyscss.ui.shortcuts.Popover` | دالة |
| `تيلبيسكس_وي_شورتكوتس_بوتون` | `tailpyscss.ui.shortcuts.Button` | دالة |
| `تيلبيسكس_وي_شورتكوتس_تابس` | `tailpyscss.ui.shortcuts.Tabs` | دالة |
| `تيلبيسكس_وي_شورتكوتس_تابل` | `tailpyscss.ui.shortcuts.Table` | دالة |
| `تيلبيسكس_وي_شورتكوتس_تشيكبوكس` | `tailpyscss.ui.shortcuts.Checkbox` | دالة |
| `تيلبيسكس_وي_شورتكوتس_توست` | `tailpyscss.ui.shortcuts.Toast` | دالة |
| `تيلبيسكس_وي_شورتكوتس_تولتيب` | `tailpyscss.ui.shortcuts.Tooltip` | دالة |
| `تيلبيسكس_وي_شورتكوتس_تيكستاري` | `tailpyscss.ui.shortcuts.Textarea` | دالة |
| `تيلبيسكس_وي_شورتكوتس_دروبدون` | `tailpyscss.ui.shortcuts.Dropdown` | دالة |
| `تيلبيسكس_وي_شورتكوتس_راديو` | `tailpyscss.ui.shortcuts.Radio` | دالة |
| `تيلبيسكس_وي_شورتكوتس_سبينير` | `tailpyscss.ui.shortcuts.Spinner` | دالة |
| `تيلبيسكس_وي_شورتكوتس_سويتش` | `tailpyscss.ui.shortcuts.Switch` | دالة |
| `تيلبيسكس_وي_شورتكوتس_سيديبار` | `tailpyscss.ui.shortcuts.Sidebar` | دالة |
| `تيلبيسكس_وي_شورتكوتس_سيليكت` | `tailpyscss.ui.shortcuts.Select` | دالة |
| `تيلبيسكس_وي_شورتكوتس_فوتير` | `tailpyscss.ui.shortcuts.Footer` | دالة |
| `تيلبيسكس_وي_شورتكوتس_كارد` | `tailpyscss.ui.shortcuts.Card` | دالة |
| `تيلبيسكس_وي_شورتكوتس_لابيل` | `tailpyscss.ui.shortcuts.Label` | دالة |
| `تيلبيسكس_وي_شورتكوتس_مدى` | `tailpyscss.ui.shortcuts.Range` | دالة |
| `تيلبيسكس_وي_شورتكوتس_ملف` | `tailpyscss.ui.shortcuts.File` | دالة |
| `تيلبيسكس_وي_شورتكوتس_مودال` | `tailpyscss.ui.shortcuts.Modal` | دالة |
| `تيلبيسكس_وي_شورتكوتس_نافبار` | `tailpyscss.ui.shortcuts.Navbar` | دالة |
| `تيلبيسكس_وي_شورتكوتس_هيرو` | `tailpyscss.ui.shortcuts.Hero` | دالة |
| `تيلبيسكس_وي_شورتكوتس_ينبوت` | `tailpyscss.ui.shortcuts.Input` | دالة |
| `تيلبيسكس_وي_كور_UI_كومبونينت` | `tailpyscss.ui.core.UIComponent` | دالة |
| `تيلبيسكس_وي_كور_UI_كومبونينت_ريندير` | `tailpyscss.ui.core.UIComponent.render` | دالة |
| `تيلبيسكس_كلي_كور_ذاكرة_مؤقتة_CACHE_FILE` | `tailpyscss.cli.core.cache.CACHE_FILE` | ثابت |
