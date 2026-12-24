import cadquery as cq

# Создаём 3 шара с нахлёстом
s1 = cq.Workplane("XY").sphere(25).translate((0, 0, 23))
s2 = cq.Workplane("XY").sphere(18).translate((0, 0, 61))
s3 = cq.Workplane("XY").sphere(12).translate((0, 0, 88))

# Объединяем в одно тело и подрезаем низ для устойчивости
snowman = s1.union(s2).union(s3)
cut_box = cq.Workplane("XY").box(100, 100, 50).translate((0, 0, -25))
snowman = snowman.cut(cut_box)

# Сохраняем в STEP (откроется в SolidCraft)
cq.exporters.export(snowman, "snowman.step")
