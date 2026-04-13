{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "toc_visible": true,
      "authorship_tag": "ABX9TyP5RoRmSeILjCo3fD1Wrifn"
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "execution_count": 2,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "BP-Jq1CkKrLE",
        "outputId": "a2adf998-88e1-4424-e545-09e583c326a7"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "f1(x)의 근 ≈ 1.521385\n",
            "f2(x)의 근 ≈ 0.739090\n",
            "f3(x)의 근 ≈ 0.619064\n"
          ]
        }
      ],
      "source": [
        "import numpy as np\n",
        "# 1. 다양한 함수 정의 예시\n",
        "def f1(x):\n",
        "    return x**3 - x - 2\n",
        "def f2(x):\n",
        "    return np.cos(x) - x\n",
        "def f3(x):\n",
        "    return np.exp(x) - 3*x\n",
        "# 2. 이분법(Bisection Method) 구현\n",
        "def bisection_method(f, a, b, tol=1e-5, max_iter=100):\n",
        "    if f(a) * f(b) >= 0:\n",
        "        raise ValueError(\"f(a)와 f(b)의 부호가 같아 이분법 적용 불가\")\n",
        "    steps = []\n",
        "    for _ in range(max_iter):\n",
        "        c = (a + b) / 2 #동작코드 1\n",
        "        steps.append((a, b, c, f(c)))\n",
        "        if abs(f(c)) < tol or (b - a)/2 < tol:\n",
        "            break\n",
        "        if f(a) * f(c) < 0: #동작코드 2\n",
        "            b = c #동작코드 3\n",
        "        else:\n",
        "            a = c #동작코드 4\n",
        "    return c, steps\n",
        "\n",
        "root1, steps1 = bisection_method(f1, 1, 2)\n",
        "print(f\"f1(x)의 근 ≈ {root1:.6f}\") #동작코드 1\n",
        "\n",
        "root2, steps2 = bisection_method(f2, 0, 1)\n",
        "print(f\"f2(x)의 근 ≈ {root2:.6f}\") #동작코드 2\n",
        "\n",
        "root3, steps3 = bisection_method(f3, 0, 1)\n",
        "print(f\"f3(x)의 근 ≈ {root3:.6f}\") #동작코드 3"
      ]
    }
  ]
}
