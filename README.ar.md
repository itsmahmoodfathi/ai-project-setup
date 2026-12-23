<p align="center"><img alt="AI Project Setup" src="assets/readme-hero-ar.png" width="100%"></p>

<p align="center"><a href="README.md"><b>English</b></a></p>

<div dir="rtl">

# AI Project Setup

**الـ AI يفتكر القواعد والخطوة الجاية، في أي أداة.** زهقت من شرح مشروعك من الأول في كل شات جديد؟ البلجن ده بيكتب قواعدك، ووصلت لفين، والخطوة الجاية في كام ملف صغير. ابدأ في Claude وكمّل في ChatGPT أو Cursor، وهيعرف وقفت فين.

<p align="center"><img alt="مثال" src="assets/readme-demo.gif" width="100%"></p>

## التثبيت

اختار الأداة اللي بتستخدمها.

<img alt="خطوات التثبيت في تطبيق Claude" src="assets/readme-install-ar.png" width="100%">

<details open>
<summary><b>تطبيق Claude أو claude.ai (الأسهل، وعلى الخطة المجانية كمان)</b></summary>

1. افتح **Plugins** من القايمة الجانبية، وبعدها **Add** وبعدها **Add marketplace**. (في بعض حسابات الشغل هتلاقي **Customize** الأول، و **Plugins** جواها.)
2. الصق `itsmahmoodfathi/plugins` ووافق.
3. دوس **Add** جنب **ai-project-setup**.
4. افتح شات جديد وقول **"set up this project"**.

مش لاقي Add marketplace؟ نزّل `ai-project-setup-plugin.zip` من [آخر إصدار](https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest) واختار **Upload plugin**.

</details>

<details>
<summary><b>Claude Code أو تبويب Code في تطبيق Claude</b></summary>

الصق السطر ده وهو هينزّل لوحده:

```
Install the plugin from https://github.com/itsmahmoodfathi/ai-project-setup
```

وبعدها افتح session جديدة وقول **"set up this project"**.

</details>

<details>
<summary><b>Codex وتطبيق ChatGPT على الكمبيوتر</b></summary>

```
codex plugin marketplace add itsmahmoodfathi/plugins
codex plugin add ai-project-setup@itsmahmoodfathi
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```
gemini extensions install https://github.com/itsmahmoodfathi/ai-project-setup
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
copilot plugin install ai-project-setup@itsmahmoodfathi
```

</details>

<details>
<summary><b>Cursor وأي أداة تانية</b></summary>

محتاج [Node.js](https://nodejs.org):

```
npx skills@latest add itsmahmoodfathi/ai-project-setup
```

</details>

<details>
<summary><b>ChatGPT على الويب أو تطبيق Gemini</b></summary>

1. نزّل ملفات الـ skills من [آخر إصدار](https://github.com/itsmahmoodfathi/ai-project-setup/releases/latest) وفك الضغط.
2. اعمل Project في ChatGPT أو Gem في Gemini وضيف ملفات `SKILL.md`.
3. قول: **"امشي على ملف SKILL.md المناسب لطلبي"**.

</details>

## أول مرة تستخدم Claude Code؟

مش محتاج تعرف الـ terminal، ومش محتاج تعمل أي فولدر قبلها.

1. نزّل [تطبيق Claude](https://claude.com/download) على Windows أو Mac، وادخل بحساب عليه اشتراك مدفوع.
2. **على Windows بس:** نزّل [Git for Windows](https://git-scm.com/download/win)، وسيب كل الاختيارات زي ما هي، واقفل تطبيق Claude وافتحه تاني.
3. افتح تبويب **Code** واختار أي فولدر، مثلًا Documents.
4. الصق سطر التثبيت، ووافق لما يطلب يشغّل أمر، وافتح session جديدة لما يخلص.
5. قول **"set up this project"**. هيسألك كام سؤال، ويعمل الفولدر، ويقولك تفتح أنهي فولدر المرة الجاية.

## تقدر تقول إيه

اتكلم عادي، بالعربي أو الإنجليزي.

| قول | تاخد |
|---|---|
| "جهّز المشروع ده" | يسألك 5 أسئلة بالكتير ويكتب الملفات، ومش بيمسح ملفاتك |
| "اقفل الشغل النهارده" | يحفظ اللي خلص واللي مستني والخطوة الجاية |
| "من هنا ورايح ..." | يحط القاعدة في مكانها الواحد بسببها |
| "اكتب لي تعليمات المشروع" | نص قصير تلصقه مرة واحدة في Claude أو ChatGPT |
| "حوّل ده لـ skill" | شغل بتكرره يبقى skill بتناديها باسمها |
| "راجع إعداد المشروع" | درجة من 100 ويصلح اللي آمن يتصلح |

## بيكتب إيه

| الملف | فيه إيه |
|---|---|
| `AGENTS.md` | القواعد |
| `HANDOFF.md` | خلص إيه، ومستني إيه، والخطوة الجاية |
| `START-HERE.md` | كل حاجة مكانها فين |
| `PROJECT-INSTRUCTIONS.md` | النص اللي تلصقه مرة واحدة |
| `docs/DECISIONS.md` | كل قاعدة اتكتبت ليه وإمتى |

ينفع لأي مشروع: كود، محتوى، بحث، كورس، شغل. مش محتاج تعدّل الملفات بإيدك.

## حدوده بصراحة

- الملفات بتفيد لما الـ AI يقدر يقراها. في شات الويب ضيفها لـ Project.
- الملفات بترشد الـ AI بس مش بتجبره. خلي الموافقات المهمة عندك.
- متكتبش فيها باسوردات.

## حاجة مش شغالة؟

- الـ skill مش بتبدأ: افتح شات أو session **جديدة**.
- رسالة عن `git` على Windows: نزّل Git for Windows وافتح التطبيق تاني.
- أي حاجة تانية: [اكتب لي هنا](https://github.com/itsmahmoodfathi/ai-project-setup/issues/new/choose) الأداة والجهاز والرسالة اللي ظهرت.

التحديث والتفاصيل في [الصفحة الإنجليزي](README.md#update). مجاني برخصة [MIT](LICENSE).

</div>
