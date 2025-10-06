from PIL import Image

def resize_image(input_path, output_path, scale=0.5):
  img = Image.open(input_path)
  new_size = (int(img.width*scale), int(img.height*scale))
  img_resized = img.resize(new_size)
  img_resized.save(output_path)
  print(f"Image saved to {output_path} with size {new_size}")

if __name__ == "__main__":
  resoze_iamge("input.jpg", "output.jpg")
