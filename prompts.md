# Промпты для генерации

Восемь клипов по 3–4 секунды. Все делаются из картинки (image-to-video): сначала берёшь фото или генеришь кадр, потом оживляешь. Сервис любой — Kling, Runway, Luma, Veo, Sora.

Промпты на английском: модели понимают его заметно лучше, чем русский. Держать их скучными — чем меньше просишь, тем меньше артефактов.

Общая приписка ко всем клипам (копировать в конец промпта):

```
slow subtle motion, static camera, no people moving, no text, no logos,
cinematic, shallow depth of field, 4 seconds
```

Общий негатив, если сервис его принимает:

```
distorted faces, extra fingers, morphing objects, text, watermark, fast motion
```

---

## 1. Жетон метро

Самый важный клип фильма. Делать первым и с несколькими вариантами.

```
Close-up of a small light blue plastic subway token with an embossed letter M,
lying on a dark matte surface, slowly rotating, single soft side light,
dust particles in the air
```

Если жетон найдётся живьём — снять на телефон и оживлять уже своё фото, это всегда лучше генерации.

## 2. Письмо о штрафе

```
An old paper envelope and a folded official letter on a wooden table,
warm dim lamp light, slight paper movement from air, vintage 2010s look
```

## 3. Отрывной календарь

```
A paper tear-off wall calendar, single page slowly lifting at the corner,
dim room, warm light from a window, grainy analog film look
```

## 4. Старый телевизор

```
An old CRT television on a cabinet in a dark living room,
static noise flickering on the screen, faint glow on the walls, 1990s interior
```

## 5. Турникет в метро

```
A Soviet era subway turnstile in an empty marble station hall,
cold fluorescent light, no people, slow push in
```

## 6. Очередь в кабинет

Лица не показываем — только спины, иначе нейросеть их исказит.

```
A line of people seen from behind waiting in a narrow government office corridor,
closed wooden door with a small window, fluorescent light, faces not visible,
documentary style
```

## 7. Старый Ташкент

```
Wide aerial view of Tashkent city in the early 2010s, low rise buildings,
hazy warm afternoon light, very slow drift forward
```

## 8. Пустой кабинет первых лет

```
An empty modern office room with bare white walls and a few desks,
morning light through large windows, no people, dust in the light beams
```

---

## Чего не генерируем

- **Архив IT Park.** Открытие 24 июля 2019, первые сотрудники, первые резиденты — только настоящие фотографии. Сгенерированное «как будто фото открытия» зал распознает, и дальше он не поверит уже ни одному кадру, включая настоящие.
- **Лица коллег.** Нейросеть уводит глаз или рот, на большом экране это видно мгновенно, и люди смеются не там, где задумано. Фото людей остаются фотографиями.
- **Два сгенерированных кадра подряд.** По одному, между реальными: подряд они выдают себя фактурой.

## Сколько заказывать

Ставить в очередь 8–10 клипов с запасом: примерно половина выйдет с артефактами. Отправил — и идёшь дальше заниматься голосом, рендер идёт сам.

Готовые клипы складывать в `03-generacii/`, отдельно от реального архива в `02-arhiv/`, чтобы при монтаже не перепутать.
