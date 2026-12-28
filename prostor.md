---
layout: project
title: "Prostor"
permalink: /prostor/
description: "Графический движок для ИИ-агентов: открытые миры с красивой графикой, Scala 3 и Vulkan 1.3"
image: /assets/images/prostor/islands.jpg
ref: prostor-home
---

<p class="lead">Графический движок для ИИ-агентов: говоришь нейронке, какую игру хочешь, даёшь ей движок, и она сразу делает открытый мир с красивой графикой.</p>

![Самолёт над островами на закате](/assets/images/prostor/islands.jpg)

{% include agent-prompt.html %}

<p class="links">
  <a href="https://github.com/Kright/Prostor">GitHub</a>
  <a href="https://www.youtube.com/watch?v=Yk99zl-ugh0">Видео с машинками и самолётиком</a>
  <a href="https://github.com/Kright/Prostor/blob/master/docs/game-agents.md">Документация для агента</a>
  <a href="#try">Как попробовать</a>
  <a href="#notes">Заметки о движке</a>
</p>

Написан на Scala 3 и Vulkan 1.3, работает на Windows, Linux и Steam Deck, лицензия MIT.

Это не игровой движок целиком. Физики и звука в нём нет, цикл игры пишете вы сами, а Prostor рисует мир.

<div class="gallery">
  <figure>
    <img src="/assets/images/prostor/clouds.jpg" alt="Самолёт над облаками">
    <figcaption>Объёмные облака, сквозь них можно пролететь</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/stars.jpg" alt="Самолёт под звёздным небом">
    <figcaption>Настоящие звёзды по дате, времени и месту</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/reflections.jpg" alt="Остров отражается в полированном крыле">
    <figcaption>Отражения трассировкой лучей</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/night.jpg" alt="Ночная улица с фонарями">
    <figcaption>Ночная улица, у фонарей есть тени</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/drift.jpg" alt="Машина в дыму из-под колёс">
    <figcaption>Дым из-под колёс</figcaption>
  </figure>
  <figure>
    <img src="/assets/images/prostor/editor.jpg" alt="Редактор сцен">
    <figcaption>Редактор сцен, управление похоже на Blender</figcaption>
  </figure>
</div>

## Что он умеет

- Небо по физике: по дате, времени и месту на Земле получаются солнце, луна, планеты и 9600 настоящих звёзд
- Объёмные облака, сквозь которые можно пролететь
- Свет в настоящих единицах, люксах и канделах, и "глаз", который привыкает к освещению. Полдень, закат и ночь с фонарями работают в одной программе без подкручивания яркости
- Тени от солнца, луны и фонарей, даже если на улице тысяча фонарей
- Отражения трассировкой лучей, если видеокарта умеет
- Дым, который подсвечивают фонари и низкое солнце
- Большие миры: координаты в `Double`, куски мира подгружаются на ходу
- Три монитора как три вида одного кадра, у каждого свой угол

Агент может проверить себя сам: игра запускается без окна и сохраняет кадр в png, а работающая программа отвечает на вопросы по MCP.

## Как попробовать {#try}

Нужны JDK 25, sbt и видеокарта с Vulkan 1.3. Быстрее всего посмотреть на самолёт над островами:

```bash
git clone https://github.com/Kright/Prostor
cd Prostor
sbt islands/run
```

Первый запуск несколько минут компилирует движок. Мышь управляет самолётом, Shift и Ctrl - газом, а Tab переключает закат, облака, деревню в сумерках и звёзды.

Как подключить движок к своему проекту, написано в [README](https://github.com/Kright/Prostor#readme). Если игру будет писать агент, дайте ему [docs/game-agents.md](https://github.com/Kright/Prostor/blob/master/docs/game-agents.md).

## Чего пока нет

- Это самая первая версия, API ещё будет меняться
- Готовых травы, деревьев, дорог и озёр пока нет, ими я займусь дальше
- Ambient occlusion, дождя, снега и анимаций из glTF тоже пока нет
- VR в планах
- На встроенной графике Intel могут быть проблемы
- macOS сейчас не поддерживается
- Телефонов и браузера не будет: движок низкоуровневый, поверх десктопного Vulkan

Если чего-то не хватает или что-то сломалось, пишите в [issues](https://github.com/Kright/Prostor/issues).

## Заметки о движке {#notes}

{% include notes.html lang="ru" posts=site.tags.prostor %}
