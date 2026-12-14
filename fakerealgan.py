# 12. Real vs Fake Image Detection using a GAN (tiny version, no library)
# Images are 3 x 3 black and white pictures, written as 9 numbers (0 or 1), row by row.
# Generator     : makes fake images from random noise.
# Discriminator : learns to give a high score to real images and a low score to fake ones.
# After training, the Discriminator is used to check a new image.
# Sample input:
#   Number of real images: 3
#   Real image 1: 0 1 0 0 1 0 0 1 0
#   Real image 2: 1 0 0 1 0 0 1 0 0
#   Real image 3: 0 0 1 0 0 1 0 0 1
#   Epochs: 2000
#   Learning rate: 0.1
#   Image to test: 0 1 0 0 1 0 0 1 0

seed = 4321


def random_number():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed / 2147483648


def sigmoid(x):
    if x > 30:
        x = 30
    if x < -30:
        x = -30
    return 1 / (1 + 2.718281828459045 ** (-x))


def make_fake(g):
    fake = []
    for i in range(9):
        fake.append(sigmoid(g[i] + random_number() * 2 - 1))
    return fake


def discriminator(w, c, image):
    total = c
    for i in range(9):
        total = total + w[i] * image[i]
    return sigmoid(total)


def train(real_images, epochs, lr):
    g = [0.0] * 9
    w = [0.0] * 9
    c = 0.0
    for epoch in range(epochs):
        # Step 1: train the Discriminator
        index = int(random_number() * len(real_images))
        real = real_images[index]
        fake = make_fake(g)
        d_real = discriminator(w, c, real)
        d_fake = discriminator(w, c, fake)
        for i in range(9):
            w[i] = w[i] - lr * (-(1 - d_real) * real[i] + d_fake * fake[i])
        c = c - lr * (-(1 - d_real) + d_fake)

        # Step 2: train the Generator
        fake = make_fake(g)
        d_fake = discriminator(w, c, fake)
        for i in range(9):
            slope = fake[i] * (1 - fake[i])
            g[i] = g[i] - lr * (-(1 - d_fake) * w[i] * slope)
    return [g, w, c]


def average_score(images, w, c):
    total = 0
    for image in images:
        total = total + discriminator(w, c, image)
    return total / len(images)


def print_image(image):
    for r in range(3):
        line = ""
        for k in range(3):
            if image[r * 3 + k] > 0.5:
                line = line + "# "
            else:
                line = line + ". "
        print(line)
    print()


count = int(input("Number of real images: "))
real_images = [
    [float(word) for word in input("Real image " + str(i + 1) + ": ").split()]
    for i in range(count)
]
epochs = int(input("Epochs: "))
lr = float(input("Learning rate: "))
result = train(real_images, epochs, lr)
g = result[0]
w = result[1]
c = result[2]

print()
print("Image made by the trained Generator:")
print_image(make_fake(g))

fake_images = []
for i in range(20):
    fake_images.append(make_fake(g))
real_score = average_score(real_images, w, c)
fake_score = average_score(fake_images, w, c)
limit = (real_score + fake_score) / 2
print("Average score of real images:", round(real_score, 3))
print("Average score of fake images:", round(fake_score, 3))

test_image = [float(word) for word in input("Image to test (9 numbers): ").split()]
score = discriminator(w, c, test_image)
print("Score of your image:", round(score, 3))
if score >= limit:
    print("Result: REAL image")
else:
    print("Result: FAKE image")
