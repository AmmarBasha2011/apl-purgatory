Last updated: 2026-12-04

# مكتبة purgatory للغة APL

مكتبة purgatory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `purgatory`.

## التثبيت

```
عمار مكتبة تحميل purgatory
```

أو من داخل مشروعك:

```apl
استورد purgatory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `purgatory`، فلازم تكون متسطبة:

```
pip install purgatory
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 31، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بورجاتوري_دومين_موديل_حالة` | `purgatory.domain.model.State` | دالة |
| `بورجاتوري_دومين_موديل_حالة_هاندل_استثناء` | `purgatory.domain.model.State.handle_exception` | دالة |
| `بورجاتوري_دومين_موديل_حالة_هاندل_جديد_ريكويست` | `purgatory.domain.model.State.handle_new_request` | دالة |
| `بورجاتوري_دومين_موديل_حالة_هاندل_نهاية_ريكويست` | `purgatory.domain.model.State.handle_end_request` | دالة |
| `بورجاتوري_دومين_موديل_كلوسيد_حالة` | `purgatory.domain.model.ClosedState` | دالة |
| `بورجاتوري_دومين_موديل_كلوسيد_حالة_هاندل_استثناء` | `purgatory.domain.model.ClosedState.handle_exception` | دالة |
| `بورجاتوري_دومين_موديل_كلوسيد_حالة_هاندل_جديد_ريكويست` | `purgatory.domain.model.ClosedState.handle_new_request` | دالة |
| `بورجاتوري_دومين_موديل_كلوسيد_حالة_هاندل_نهاية_ريكويست` | `purgatory.domain.model.ClosedState.handle_end_request` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست` | `purgatory.domain.model.Context` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست_ريكوفير_فيلور` | `purgatory.domain.model.Context.recover_failure` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست_ضبط_حالة` | `purgatory.domain.model.Context.set_state` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست_مارك_فيلور` | `purgatory.domain.model.Context.mark_failure` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست_هاندل_استثناء` | `purgatory.domain.model.Context.handle_exception` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست_هاندل_جديد_ريكويست` | `purgatory.domain.model.Context.handle_new_request` | دالة |
| `بورجاتوري_دومين_موديل_كونتيكست_هاندل_نهاية_ريكويست` | `purgatory.domain.model.Context.handle_end_request` | دالة |
| `بورجاتوري_دومين_موديل_هالف_وبينيد_حالة` | `purgatory.domain.model.HalfOpenedState` | دالة |
| `بورجاتوري_دومين_موديل_هالف_وبينيد_حالة_هاندل_استثناء` | `purgatory.domain.model.HalfOpenedState.handle_exception` | دالة |
| `بورجاتوري_دومين_موديل_هالف_وبينيد_حالة_هاندل_جديد_ريكويست` | `purgatory.domain.model.HalfOpenedState.handle_new_request` | دالة |
| `بورجاتوري_دومين_موديل_هالف_وبينيد_حالة_هاندل_نهاية_ريكويست` | `purgatory.domain.model.HalfOpenedState.handle_end_request` | دالة |
| `بورجاتوري_دومين_موديل_وبينيد_حالة` | `purgatory.domain.model.OpenedState` | دالة |
| `بورجاتوري_دومين_موديل_وبينيد_حالة_هاندل_استثناء` | `purgatory.domain.model.OpenedState.handle_exception` | دالة |
| `بورجاتوري_دومين_موديل_وبينيد_حالة_هاندل_جديد_ريكويست` | `purgatory.domain.model.OpenedState.handle_new_request` | دالة |
| `بورجاتوري_دومين_موديل_وبينيد_حالة_هاندل_نهاية_ريكويست` | `purgatory.domain.model.OpenedState.handle_end_request` | دالة |
| `بورجاتوري_دومين_ميساجيس_أساس_كوماند` | `purgatory.domain.messages.base.Command` | دالة |
| `بورجاتوري_دومين_ميساجيس_أساس_ميساج` | `purgatory.domain.messages.base.Message` | دالة |
| `بورجاتوري_دومين_ميساجيس_أساس_يفينت` | `purgatory.domain.messages.base.Event` | دالة |
| `بورجاتوري_دومين_ميساجيس_كوماندس_إنشاء_سيركويت_بريكير` | `purgatory.domain.messages.commands.CreateCircuitBreaker` | دالة |
| `بورجاتوري_دومين_ميساجيس_يفينتس_سيركويت_بريكير_ريكوفيريد` | `purgatory.domain.messages.events.CircuitBreakerRecovered` | دالة |
| `بورجاتوري_دومين_ميساجيس_يفينتس_سيركويت_بريكير_فيليد` | `purgatory.domain.messages.events.CircuitBreakerFailed` | دالة |
| `بورجاتوري_دومين_ميساجيس_يفينتس_سيركويت_بريكير_كريتيد` | `purgatory.domain.messages.events.CircuitBreakerCreated` | دالة |
| `بورجاتوري_دومين_ميساجيس_يفينتس_كونتيكست_تشانجيد` | `purgatory.domain.messages.events.ContextChanged` | دالة |
| `بورجاتوري_دومين_موديل_HALF_وبينيد` | `purgatory.domain.model.HALF_OPENED` | ثابت |
| `بورجاتوري_دومين_موديل_كلوسيد` | `purgatory.domain.model.CLOSED` | ثابت |
| `بورجاتوري_دومين_موديل_وبينيد` | `purgatory.domain.model.OPENED` | ثابت |
