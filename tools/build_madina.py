"""Madina case study: /work/madina and /ar/work/madina.
Text is taken from the Madina boards on Behance (landing page copy)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from case_lib import analytics, stack, block, items, write

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
P = dict(slug="madina", name="Madina", date="2026-06",
         behance="https://www.behance.net/gallery/250382049/UI-design-to-Madina-Landing-Page-(-UI-UX-design-)")

SHOTS = [  # (file, w, h, alt EN, alt AR) — Behance order
    ("landing-hero", 1400, 932, "Madina landing page on a tablet: one platform to manage and trade property",
     "صفحة هبوط مدنة على تابلت: منصة متكاملة لإدارة وتداول العقارات"),
    ("about", 1400, 844, "Madina landing page: about us, mission and vision",
     "صفحة هبوط مدنة: من نحن وهدفنا ورؤيتنا"),
    ("cta-footer", 1400, 856, "Madina landing page: book a demo, talk to a consultant, and the footer",
     "صفحة هبوط مدنة: احجز عرضًا توضيحيًا وتحدث مع مستشار والتذييل"),
    ("overview", 1400, 1398, "The full Madina landing page shown on two tablets",
     "صفحة هبوط مدنة كاملة على جهازي تابلت"),
]

EN = dict(
    lang="en", analytics=analytics(ROOT, "products/baytak.html"),
    crumb_home="Home", crumb_work="Work",
    title="Madina — PropTech Landing Page UI/UX | BLD Labs",
    ld_name="Madina — proptech landing page UI/UX",
    desc="Case study: BLD Labs designed the Arabic landing page for Madina, a Saudi proptech platform that brings property management (HOM) and ownership trading (Wesal) into one place.",
    tag="// CASE STUDY — PROPTECH · LANDING PAGE",
    cover_alt="Madina landing page on a laptop: one platform to manage and trade property",
    lead="One platform to manage and trade property. Madina is the parent brand behind two products: HOM for running properties and Wesal for trading ownership. We designed the landing page that explains both in one Arabic-first story and leads real-estate companies to a single next step: book a demo.",
    facts=[("CLIENT", "MADINA"), ("INDUSTRY", "PROPTECH · REAL ESTATE"), ("SCOPE", "UI/UX · LANDING PAGE"),
           ("PLATFORMS", "WEB"), ("MARKET", "SAUDI ARABIA · ARABIC RTL"), ("YEAR", "2026")],
    challenge_h="Two products, one brand, and a visitor who knows neither.",
    challenge_p="HOM and Wesal solve different problems for the same companies. Shown side by side with no story, they look like two unrelated tools, and the visitor has to work out alone which one they need and why they belong together.",
    solution_h="Start with the market’s problem, then show the system.",
    solution_p="The page opens with one clear promise, names the daily problems of real-estate companies, presents Madina as one platform for the whole life of a property, and only then introduces HOM and Wesal as its two parts. Every section leads to the same action.",
    h_pains="// THE PROBLEMS THE PAGE NAMES",
    pains=["Scattered systems — several programs that don’t talk to each other, so data gets lost",
           "Complicated paperwork — contracts and collection on paper slow the work and add mistakes",
           "No visibility — accurate, instant reports on the portfolio are hard to get",
           "Disconnected operations — the leasing team and the sales and ownership-transfer team work apart"],
    h_features="// WHAT THE PAGE DOES",
    features=[("One promise up top", "The hero says what Madina is in one line, with HOM and Wesal visible in the picture and two actions: book a demo, or see how it works."),
              ("Problem before product", "Four short cards describe what real-estate companies deal with every day, before any feature is mentioned."),
              ("The whole property cycle", "One section presents Madina as an operating system that connects everyone, from developer to tenant and from seller to buyer."),
              ("One technical environment", "A single database, automated workflows, access from anywhere and links to external systems, explained in plain cards."),
              ("Two products, side by side", "HOM and Wesal each get a card with what it does and its own sign-up button, so the visitor picks the right one."),
              ("A clear ending", "The last section asks one question — ready to move your business to the digital future? — and offers a demo or a consultant.")],
    h_screens="// THE SCREENS",
    h_family="// THE MADINA FAMILY",
    family='<div class="svc__next"><a href="/work/hom" data-hover><span>PROPERTY MANAGEMENT</span><b>HOM →</b></a><a href="/work/wesal" data-hover><span>PROPERTY INVESTMENT</span><b>Wesal →</b></a></div>',
    h_built="// WHAT WE DELIVERED",
    built=[("Page story &amp; UX", "The order of the page, from promise to problem to products to demo, planned before the visual design."),
           ("Landing page UI", "The complete page in Arabic, right-to-left: hero, problems, platform, products, about, call to action and footer."),
           ("Visual direction", "Deep navy and green with calm, light sections, so the parent brand sits comfortably next to HOM and Wesal.")],
)

AR = dict(
    lang="ar", analytics=analytics(ROOT, "ar/products/baytak.html"),
    crumb_home="الرئيسية", crumb_work="أعمالنا",
    title="مدنة — تصميم صفحة هبوط لمنصة عقارية | BLD Labs",
    ld_name="مدنة — تصميم صفحة هبوط لمنصة عقارية",
    desc="دراسة حالة: صمّمت BLD Labs صفحة هبوط مدنة، منصة عقارية سعودية تجمع إدارة الأملاك (هوم) وتداول الملكية (وصال) في مكان واحد.",
    tag="// دراسة حالة — تقنية عقارية · صفحة هبوط",
    cover_alt="صفحة هبوط مدنة على لابتوب: منصة متكاملة لإدارة وتداول العقارات",
    lead="منصة متكاملة لإدارة وتداول العقارات. مدنة هي العلامة الأم لمنتجين: هوم لإدارة الأملاك، ووصال لتداول الملكية. صمّمنا صفحة الهبوط التي تشرح الاثنين في قصة عربية واحدة، وتقود الشركات العقارية إلى خطوة واحدة واضحة: احجز عرضًا توضيحيًا.",
    facts=[("العميل", "MADINA"), ("المجال", "تقنية عقارية"), ("النطاق", "UI/UX · صفحة هبوط"),
           ("المنصات", "ويب"), ("السوق", "السعودية · عربي RTL"), ("السنة", "2026")],
    challenge_h="منتجان، وعلامة واحدة، وزائر لا يعرف أيًّا منهما.",
    challenge_p="هوم ووصال يحلّان مشكلتين مختلفتين للشركات نفسها. وإذا عُرضا جنبًا إلى جنب بلا قصة بدَوَا أداتين لا علاقة بينهما، وعلى الزائر أن يكتشف وحده أيهما يحتاج ولماذا يجتمعان.",
    solution_h="نبدأ بمشكلة السوق، ثم نعرض المنظومة.",
    solution_p="تفتح الصفحة بوعد واحد واضح، ثم تسمّي المشكلات اليومية للشركات العقارية، وتقدّم مدنة كمنصة واحدة تدير دورة حياة العقار بالكامل، وبعدها فقط تعرّف بهوم ووصال كجزأين منها. وكل قسم يقود إلى الخطوة نفسها.",
    h_pains="// المشكلات التي تسمّيها الصفحة",
    pains=["أنظمة مشتّتة — برامج متعددة لا تتواصل مع بعضها فتضيع البيانات",
           "أعمال ورقية معقّدة — الاعتماد على الورق في العقود والتحصيل يبطئ العمل ويزيد الأخطاء",
           "غياب الرؤية — صعوبة الحصول على تقارير دقيقة وفورية عن أداء المحفظة العقارية",
           "عمليات منفصلة — فريق التأجير بعيد عن فريق البيع ونقل الملكية"],
    h_features="// ماذا تفعل الصفحة",
    features=[("وعد واحد في البداية", "الواجهة تقول ما هي مدنة في سطر، وهوم ووصال ظاهران في الصورة، مع خطوتين: احجز عرضًا توضيحيًا أو شاهد كيف يعمل."),
              ("المشكلة قبل المنتج", "أربع بطاقات قصيرة تصف ما تواجهه الشركات العقارية كل يوم، قبل ذكر أي ميزة."),
              ("دورة حياة العقار كاملة", "قسم يقدّم مدنة كنظام تشغيل يربط جميع الأطراف، من المطوّر إلى المستأجر ومن البائع إلى المشتري."),
              ("بيئة تقنية واحدة", "قاعدة بيانات موحّدة وتدفق عمل آلي ووصول من أي مكان وربط بالأنظمة الخارجية، في بطاقات بسيطة."),
              ("منتجان جنبًا إلى جنب", "لكل من هوم ووصال بطاقة تشرح ما يقدّمه وزر اشتراك خاص به، ليختار الزائر ما يناسبه."),
              ("نهاية واضحة", "القسم الأخير يسأل سؤالًا واحدًا: هل أنت مستعد لنقل أعمالك إلى المستقبل الرقمي؟ ثم يعرض حجز عرض توضيحي أو التحدث مع مستشار.")],
    h_screens="// الشاشات",
    h_family="// عائلة مدنة",
    family='<div class="svc__next"><a href="/ar/work/hom" data-hover><span>إدارة الأملاك</span><b>هوم ←</b></a><a href="/ar/work/wesal" data-hover><span>الاستثمار العقاري</span><b>وصال ←</b></a></div>',
    h_built="// ما سلّمناه",
    built=[("قصة الصفحة وتجربة الاستخدام", "ترتيب الصفحة من الوعد إلى المشكلة إلى المنتجات إلى حجز العرض، خطّطناه قبل التصميم البصري."),
           ("واجهة صفحة الهبوط", "الصفحة كاملة بالعربية ومن اليمين لليسار: الواجهة والمشكلات والمنصة والمنتجات ومن نحن والدعوة الأخيرة والتذييل."),
           ("الاتجاه البصري", "كحلي عميق وأخضر مع أقسام فاتحة هادئة، لتقف العلامة الأم بانسجام بجانب هوم ووصال.")],
)


def middle(L):
    ar = L["lang"] == "ar"
    shots = [(f, w, h, a_ar if ar else a_en) for f, w, h, a_en, a_ar in SHOTS]
    return block(L["h_screens"], stack("madina", shots)) + "\n" + block(L["h_family"], L["family"])


write(ROOT, P, [(EN, middle(EN)), (AR, middle(AR))])
