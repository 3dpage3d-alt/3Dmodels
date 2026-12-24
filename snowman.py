import cadquery as cq

# 1. Тело: 3 шара с нахлёстом
s1 = cq.Workplane("XY").sphere(25).translate((0, 0, 23))
s2 = cq.Workplane("XY").sphere(18).translate((0, 0, 61))
s3 = cq.Workplane("XY").sphere(12).translate((0, 0, 88))

snowman = s1.union(s2).union(s3)

# Подрезаем низ для устойчивости на столе
cut_box = cq.Workplane("XY").box(100, 100, 50).translate((0, 0, -25))
snowman = snowman.cut(cut_box)

# 2. Нос-морковка (смотрит вперёд вдоль оси +Y, слегка утоплен в голову)
carrot = (
    cq.Workplane("XZ")
    .workplane(offset=9.5)
    .center(0, 88)
    .circle(2.2)
    .workplane(offset=14)
    .circle(0.3)
    .loft()
)
snowman = snowman.union(carrot)

# 3. Глаза (две полусферы на верхней части головы)
eye_l = cq.Workplane("XY").sphere(1.5).translate((-4.2, 10.5, 92.5))
eye_r = cq.Workplane("XY").sphere(1.5).translate((4.2, 10.5, 92.5))
snowman = snowman.union(eye_l).union(eye_r)

# 4. Пуговицы (3 штуки на среднем шаре)
btn1 = cq.Workplane("XY").sphere(1.8).translate((0, 16.5, 67))
btn2 = cq.Workplane("XY").sphere(1.8).translate((0, 17.5, 61))
btn3 = cq.Workplane("XY").sphere(1.8).translate((0, 16.5, 55))
snowman = snowman.union(btn1).union(btn2).union(btn3)

# 5. Ведро на голове (усечённый конус с небольшим наклоном набекрень)
bucket = (
    cq.Workplane("XY")
    .circle(8.5)
    .workplane(offset=14)
    .circle(6.2)
    .loft()
    .rotate((0, 0, 0), (0, 1, 0), 8)  # лёгкий наклон вбок
    .translate((1.2, 0, 98.5))
)
snowman = snowman.union(bucket)

# Сохраняем готовый STEP-файл для SolidCraft
cq.exporters.export(snowman, "snowman.step")
