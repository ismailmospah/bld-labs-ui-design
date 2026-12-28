"""Wesal case study: /work/wesal and /ar/work/wesal.
Text is taken from the Wesal boards on Behance (landing page copy, dashboard screens)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from case_lib import analytics, stack, block, items, write

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
P = dict(slug="wesal", name="Wesal", date="2026-06",
         behance="https://www.behance.net/gallery/250381833/UI-design-to-Wesal-Product-(-Landing-Page-Dashboard-)")

SHOTS = [  # (file, w, h, alt EN, alt AR) — Behance order
    ("dashboard-investor", 1400, 2184, "Wesal investor dashboard: portfolio value, growth chart, open opportunities and a project study",
     "لوحة المستثمر في وصال: قيمة المحفظة ومنحنى النمو والفرص المفتوحة ودراسة مشروع"),
    ("landing-overview", 1400, 1541, "Wesal landing page: hero, problems, investment opportunities, steps and pricing",
     "صفحة هبوط وصال: الواجهة والمشكلات وفرص الاستثمار والخطوات والأسعار"),
    ("dashboard-company", 1400, 2776, "Wesal company dashboard: funding request, announcements and projects",
     "لوحة الشركة في وصال: طلب التمويل والتنبيهات والمشاريع"),
]

EN = dict(
    lang="en", analytics=analytics(ROOT, "products/baytak.html"),
    crumb_home="Home", crumb_work="Work",
    title="Wesal — Real Estate Dashboard &amp; Landing Page UI/UX | BLD Labs",
    ld_name="Wesal — real estate dashboard and landing page UI/UX",
    desc="Case study: BLD Labs designed Wesal, an Arabic real-estate platform for Saudi Arabia — an investor dashboard, a company dashboard for projects and funding, and a landing page.",
    tag="// CASE STUDY — PROPTECH · INVESTMENT",
    cover_alt="Wesal account-type screen on a tablet: welcome to Wesal",
    lead="The future of property management starts with Wesal. It is an Arabic platform for projects, units, contracts and payments, built for real-estate companies, property managers and investors in Saudi Arabia. We designed the dashboards where companies run and fund their projects and investors follow their portfolio, plus the landing page that sells it.",
    facts=[("CLIENT", "WESAL"), ("INDUSTRY", "PROPTECH · INVESTMENT"), ("SCOPE", "UI/UX · DASHBOARD · LANDING"),
           ("PLATFORMS", "WEB"), ("MARKET", "SAUDI ARABIA · ARABIC RTL"), ("YEAR", "2026")],
    challenge_h="The old way of working holds investments back.",
    challenge_p="Many companies still rely on Excel sheets, paper files or scattered systems, which wastes time and loses opportunities. On the other side, an investor needs to understand a project and trust the numbers before putting money in.",
    solution_h="One platform, with a view for each side.",
    solution_p="The company gets a dashboard for finance, projects, funding, operations and permissions. The investor gets a simpler one: portfolio, opportunities and deals. The landing page speaks to both, from the problem to pricing.",
    h_pains="// WHAT WE FIXED",
    pains=["Scattered documents — contracts, invoices and warranties stored in several places and easy to lose",
           "Unclear finances — income and expenses not linked, and reports that arrive late or wrong",
           "Disconnected systems — properties, rent and maintenance spread across tools and Excel files",
           "Maintenance chaos — lost requests, manual follow-up and no clear history of repairs"],
    h_features="// KEY FEATURES",
    features=[("Portfolio at a glance", "Portfolio value, yearly return, completed deals and deals under study, with a growth chart and a split by property type."),
              ("Investment opportunities", "Project cards with location, developer and price, each opening a full study before any decision."),
              ("The project study", "Expected yearly return, minimum investment, duration, current investors and funding progress on one screen, with “Invest now” below."),
              ("Funding requests", "A three-step form — funding type, project details, documents — so a long request feels short."),
              ("Project tracking", "Every project in one table with location, units, completion percentage and status."),
              ("Announcements &amp; permissions", "Create and manage announcements, and control what each member of the team can do.")],
    h_steps="// THREE STEPS TO GO DIGITAL",
    steps=[("Set up the digital file", "All your projects, units and payments gathered in one place."),
           ("Automate the portfolio", "Contracts documented automatically and linked with Ejar, with online payment for each unit."),
           ("Full control and growth", "The system handles collection, maintenance and alerts, with clear financial reports to plan the next step.")],
    h_screens="// THE SCREENS",
    h_built="// WHAT WE DELIVERED",
    built=[("Product &amp; UX", "Separate flows for the company and the investor, starting from choosing the account type at sign-up."),
           ("Investor dashboard", "Home, opportunities, portfolio and deals, designed so the numbers are read in seconds."),
           ("Company dashboard", "Finance, projects, funding and investments, operations, announcements, messages and permissions."),
           ("Landing page", "Hero, problems, opportunities, features, solutions by company size, steps, pricing and a contact form, Arabic and RTL-first.")],
)

AR = dict(
    lang="ar", analytics=analytics(ROOT, "ar/products/baytak.html"),
    crumb_home="الرئيسية", crumb_work="أعمالنا",
    title="وصال — تصميم لوحة تحكم وصفحة هبوط لمنصة عقارية | BLD Labs",
    ld_name="وصال — تصميم لوحة تحكم وصفحة هبوط لمنصة عقارية",
    desc="دراسة حالة: صمّمت BLD Labs منصة وصال العقارية في السعودية — لوحة للمستثمر، ولوحة للشركة لإدارة المشاريع والتمويل، وصفحة هبوط.",
    tag="// دراسة حالة — تقنية عقارية · استثمار",
    cover_alt="شاشة اختيار نوع الحساب في وصال على تابلت: مرحبًا بك في وصال",
    lead="مستقبل إدارة العقارات يبدأ مع وصال. منصة عربية لإدارة المشاريع والوحدات والعقود والمدفوعات، للشركات العقارية ومديري الأملاك والمستثمرين في السعودية. صمّمنا لوحات التحكم التي تدير منها الشركات مشاريعها وتموّلها ويتابع منها المستثمر محفظته، وصفحة الهبوط التي تبيع المنتج.",
    facts=[("العميل", "WESAL"), ("المجال", "تقنية عقارية · استثمار"), ("النطاق", "UI/UX · لوحة تحكم · صفحة هبوط"),
           ("المنصات", "ويب"), ("السوق", "السعودية · عربي RTL"), ("السنة", "2026")],
    challenge_h="الطرق التقليدية أصبحت عائقًا أمام نمو الاستثمارات.",
    challenge_p="ما زالت شركات كثيرة تعتمد على جداول الإكسل أو الملفات الورقية أو أنظمة مشتّتة، فيضيع الوقت وتضيع الفرص. وعلى الجانب الآخر، يحتاج المستثمر أن يفهم المشروع ويثق في أرقامه قبل أن يضع ماله فيه.",
    solution_h="منصة واحدة، ولكل طرف واجهته.",
    solution_p="للشركة لوحة تجمع الإدارة المالية والمشاريع والتمويل والتشغيل والصلاحيات. وللمستثمر لوحة أبسط: المحفظة والفرص والصفقات. وصفحة الهبوط تخاطب الاثنين، من المشكلة حتى الأسعار.",
    h_pains="// ما الذي عالجناه",
    pains=["تشتّت المستندات — العقود والفواتير وشهادات الضمان مخزّنة في أكثر من مكان ويسهل ضياعها",
           "عدم وضوح الوضع المالي — الدخل والمصروفات غير مترابطين، والتقارير متأخرة أو غير دقيقة",
           "أنظمة متفرّقة — العقارات والإيجارات والصيانة موزّعة على أكثر من نظام وملف إكسل",
           "فوضى الصيانة — طلبات تضيع ومتابعة يدوية ولا سجل واضح للإصلاحات"],
    h_features="// أهم المميزات",
    features=[("المحفظة بنظرة واحدة", "قيمة المحفظة والعائد السنوي والصفقات المكتملة والتي تحت الدراسة، مع منحنى النمو وتوزيع الاستثمارات حسب نوع العقار."),
              ("الفرص الاستثمارية", "بطاقات للمشاريع بالموقع والمطوّر والسعر، وكل بطاقة تفتح دراسة كاملة قبل أي قرار."),
              ("دراسة المشروع", "العائد السنوي المتوقع والحد الأدنى والمدة وعدد المستثمرين ونسبة التمويل في شاشة واحدة، وتحتها «استثمر الآن»."),
              ("طلب التمويل", "نموذج من ثلاث خطوات — نوع التمويل، وتفاصيل المشروع، والمستندات — ليبدو الطلب الطويل قصيرًا."),
              ("متابعة المشاريع", "كل المشاريع في جدول واحد بالموقع وعدد الوحدات ونسبة الإنجاز والحالة."),
              ("التنبيهات والصلاحيات", "إنشاء التنبيهات وإدارتها، والتحكم في ما يستطيع كل عضو في الفريق فعله.")],
    h_steps="// ثلاث خطوات إلى العالم الرقمي",
    steps=[("إعداد الملف الرقمي", "كل مشاريعك ووحداتك ومدفوعاتك في مكان واحد."),
           ("أتمتة المحفظة والرقمنة", "توثيق العقود تلقائيًا وربطها مع «إيجار»، مع الدفع الإلكتروني لكل وحدة."),
           ("التحكم الكامل والنمو", "النظام يدير التحصيل والصيانة والتنبيهات، مع تقارير مالية واضحة تساعدك على الخطوة التالية.")],
    h_screens="// الشاشات",
    h_built="// ما سلّمناه",
    built=[("المنتج وتجربة الاستخدام", "مسار للشركة ومسار للمستثمر، يبدآن من اختيار نوع الحساب عند التسجيل."),
           ("لوحة المستثمر", "الرئيسية والفرص الاستثمارية والمحفظة والصفقات، مصمّمة لتُقرأ أرقامها في ثوانٍ."),
           ("لوحة الشركة", "الإدارة المالية والمشاريع والتمويل والاستثمارات والتشغيل والتنبيهات والرسائل والصلاحيات."),
           ("صفحة الهبوط", "الواجهة والمشكلات والفرص والمميزات والحلول حسب حجم الشركة والخطوات والأسعار ونموذج التواصل، عربي ومن اليمين لليسار.")],
)


def middle(L):
    ar = L["lang"] == "ar"
    shots = [(f, w, h, a_ar if ar else a_en) for f, w, h, a_en, a_ar in SHOTS]
    return block(L["h_steps"], f'<div class="svc__items">{items(L["steps"])}</div>') + "\n" + block(L["h_screens"], stack("wesal", shots))


write(ROOT, P, [(EN, middle(EN)), (AR, middle(AR))])
