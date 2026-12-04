from PIL import Image


def img_to_terminal(path, width=60):
  img = Image.open(path).convert("RGB")
  # Учитываем, что 1 символ по высоте вмещает 2 пикселя (верхний и нижний полублок)
  height = int(width * (img.height / img.width))
  if height % 2 != 0:
    height += 1
  img = img.resize((width, height), Image.Resampling.LANCZOS)

  for y in range(0, height, 2):
    line = ""
    for x in range(width):
      r1, g1, b1 = img.getpixel((x, y))
      r2, g2, b2 = img.getpixel((x, y + 1))
      # Верхний пиксель задаём цветом текста, нижний — цветом фона
      line += f"\033[38;2;{r1};{g1};{b1};48;2;{r2};{g2};{b2}m▀"
    print(line + "\033[0m")


img_to_terminal("photo.png")
