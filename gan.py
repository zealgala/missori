# 11. GAN Algorithm (a very small 1-D GAN, written without any library)
# Real data = numbers typed by the user.
# Generator      : fake = a * noise + b           (learns a and b)
# Discriminator  : D(x) = sigmoid(w * x + c)      (learns w and c)
# The Discriminator tries to tell real from fake.
# The Generator tries to fool the Discriminator.
# Sample input:
#   Real data: 4 5 6 5 4.5 5.5 5 5.2
#   Epochs: 3000
#   Learning rate: 0.01

seed = 12345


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


def pick_real(real_data):
    index = int(random_number() * len(real_data))
    return real_data[index]


def average(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total / len(numbers)


def train(real_data, epochs, lr):
    a = 1.0
    b = 0.0
    w = 0.1
    c = 0.0
    for epoch in range(epochs):
        # Step 1: train the Discriminator
        real = pick_real(real_data)
        fake = a * (random_number() * 2 - 1) + b
        d_real = sigmoid(w * real + c)
        d_fake = sigmoid(w * fake + c)
        w = w - lr * (-(1 - d_real) * real + d_fake * fake)
        c = c - lr * (-(1 - d_real) + d_fake)

        # Step 2: train the Generator
        z = random_number() * 2 - 1
        fake = a * z + b
        d_fake = sigmoid(w * fake + c)
        slope = -(1 - d_fake) * w
        a = a - lr * slope * z
        b = b - lr * slope

        if (epoch + 1) % (epochs // 5) == 0:
            print("Epoch", epoch + 1, ": generator a =", round(a, 3), ", b =", round(b, 3))
    return [a, b]


real_data = [float(word) for word in input("Real data (numbers): ").split()]
epochs = int(input("Epochs (at least 5): "))
lr = float(input("Learning rate: "))
result = train(real_data, epochs, lr)
a = result[0]
b = result[1]
print()
print("Average of real data:", round(average(real_data), 3))
print("5 fake numbers made by the Generator:")
for i in range(5):
    print("  ", round(a * (random_number() * 2 - 1) + b, 3))
