import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def load_user_data():
    xml = ET.parse(r"D:\python\lab-6\users.xml")
    users = xml.getroot()
    return users
def load_workouts_data():
    xml = ET.parse(r"D:\python\lab-6\workouts.xml")
    workouts = xml.getroot()
    return workouts
def get_stats(users, workouts):
    calories = 0
    duration = 0
    distance = 0
    for workout in workouts:
        workouts_number =  workout.findtext("workout_id")
        calories = calories + int(workout.findtext("calories"))
        duration = duration + float(workout.findtext("duration"))
        distance = distance + float(workout.findtext("distance"))
    for user in users:
        users_number = user.findtext("user_id")
    duration = duration / 60
    print(f"Всего тренировок: {workouts_number}\nВсего пользователей: {users_number}\nСожжено калорий: {calories}\nОбщее время: {duration:.1f} часов\nПройдено дистанции: {distance:.1f} км\n")
    return workouts_number, calories, duration, distance, users_number
def analyze_user_activity(users, workouts):
    users_data = []
    i = 0
    for user in users:
        user_data = dict()
        user_data["id"] = int(user.findtext("user_id"))
        user_data["fitness_level"] = user.findtext("fitness_level")
        user_data["name"] = user.findtext("name")
        w = 0
        c = 0
        t = 0
        for workout in workouts:
            if user.findtext("user_id") == workout.findtext("user_id"):
                w = w + 1
                c = c + int(workout.findtext("calories"))
                t = t + float(workout.findtext("duration"))
            user_data["workouts"] = w
            user_data["calories"] = c
            user_data["time"] = t
        users_data.insert(i, user_data)
        i = i + 1
    users_data.sort(key = lambda user: user["workouts"], reverse = True)
    print("ТОП 3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЯ:")
    i = 0
    xbar = []
    ybar = []
    for user in users_data:
        xbar.insert(i, user.get("name"))
        ybar.insert(i, user.get("workouts"))
        if i < 3:
            print(f"{i + 1}. {user.get("name")} ({user.get("fitness_level")})")
            print(f"Тренировок: {user.get("workouts")}")
            print(f"Калорий: {user.get("calories")}")
            print(f"Время: {(user.get("time") / 60):.1f} часов")
            print("")
        i = i + 1
    plt.figure(figsize = (8, 5))
    bars = plt.bar(xbar, ybar, color = "#FF69B4")
    plt.bar_label(bars)
    plt.title("Активность пользователей")
    plt.ylabel("Количество тренировок")
    plt.xlabel("Пользователи")
    plt.show()
    plt.figure(figsize = (8, 5))
    users_data.sort(key = lambda user: user["calories"], reverse = True)
    i = 0
    xbar = []
    ybar = []
    colors = []
    for user in users_data:
        xbar.insert(i, user.get("name"))
        ybar.insert(i, user.get("calories"))
        if user.get("fitness_level") == "продвинутый":
            colors.insert(i, "#DC143C")
        if user.get("fitness_level") == "средний":
            colors.insert(i, "#FFD700")
        if user.get("fitness_level") == "начальный":
            colors.insert(i, "#00FF7F")
        i = i + 1
    legend_elements = [
        Patch(facecolor = "#DC143C", label = "Продвинутый"),
        Patch(facecolor = "#FFD700", label = "Средний"),
        Patch(facecolor = "#00FF7F", label = "Начальный")
    ]
    plt.legend(handles = legend_elements, title = "Уровень пользователей")
    bars = plt.bar(xbar, ybar, color = colors)
    plt.bar_label(bars)
    plt.title("Cравнительная диаграмма пользователей")
    plt.ylabel("Общие калории")
    plt.xlabel("Пользователи")
    plt.show()
def analyze_workout_types(workouts):
    types = []
    counts = []
    times = []
    calories = []
    caloriesminute = []
    for workout in workouts:
        i = 0
        if not workout.findtext("type") in types:
            types.insert(i, workout.findtext("type"))
            counts.insert(i, 0)
            times.insert(i, 0)
            calories.insert(i, 0)
            caloriesminute.insert(i, 0)
            i = i + 1
        c = 0
        for type in types:
            if workout.findtext("type") == type:
                counts[c] = counts[c] + 1
                times[c] = times[c] + float(workout.findtext("duration"))
                calories[c] = calories[c] + int(workout.findtext("calories"))
                caloriesminute[c] = calories[c] / times[c]
            else:
                c =  c + 1
    i = 0
    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for type in types:
        print(f"{types[i].title()}: {counts[i]} тренировок ({((counts[i] / sum(counts)) * 100):.1f} %)")
        print(f"  Средняя длительность: {(times[i] / counts[i]):.0f} минут")
        print(f"  Средние калории: {(calories[i] / counts[i]):.0f} ккал")
        i = i + 1
    print("")
    plt.figure(figsize = (7, 7))
    plt.pie(counts, labels = types,  autopct="%1.1f%%")
    plt.title("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК")
    plt.show()
    plt.figure(figsize = (8, 5))
    bars = plt.bar(types, caloriesminute, color = "#00FA9A")
    plt.bar_label(bars)
    plt.title("Эффективность тренировок")
    plt.ylabel("Калории в минуту")
    plt.xlabel("Тип тренировки")
    plt.show()
def find_user_workouts(users, workouts, user_name):
    id = ""
    for user in users:
        if user_name.title() == user.findtext("name"):
            id = user.findtext("user_id")
            break
    i = 1
    if id == "":
        print(f"Пользователь {user_name.title()} не найден")
    else:
        for workout in workouts:
            if id == workout.findtext("user_id"):
                print(f"Тренировка {i}:")
                print(f"  Дата: {workout.findtext("date")}")
                print(f"  Тип: {workout.findtext("type")}")
                print(f"  Дистанция: {workout.findtext("distance")} км")
                print(f"  Итенсивность: {workout.findtext("intensity")}")
                print(f"  Длительность: {workout.findtext("duration")} минут")
                print(f"  Средний пульс: {workout.findtext("avg_heart_rate")}")
                print(f"  Калорий сожжено: {workout.findtext("calories")} ккал")
                i = i + 1
        print("")
def analyze_user(users, workouts):
    user_name = input("Введите имя интересующего вас пользователя: ")
    count = 0
    time = 0
    distance = 0
    calories = 0
    types = {}
    for user in users:
        if user_name.title() == user.findtext("name"):
                id = user.findtext("user_id")
                for workout in workouts:
                    if id == workout.findtext("user_id"):
                        count = count + 1
                        time = time + float(workout.findtext("duration"))
                        distance = distance + float(workout.findtext("distance"))
                        calories = calories + float(workout.findtext("calories"))
                        if not workout.findtext("type") in types:
                            types[workout.findtext("type")] = 1
                        else:
                            types[workout.findtext("type")] = types[workout.findtext("type")] + 1
                types = sorted(types.items())
                if count != 0:
                    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ПОЛЬЗОВАТЕЛЯ: {user_name.title()}")
                    print("=" * 40)
                    print(f"Возраст: {user.findtext("age")} лет, вес: {user.findtext("weight")} кг")
                    print(f"Уровень: {user.findtext("fitness_level")}")
                    print(f"Тренировок: {count}")
                    print(f"Сожжено калорий: {calories:.0f}")
                    print(f"Общее время: {(time / 60):.1f} часов")
                    print(f"Пройдено дистанции: {distance:.1f} км")
                    print(f"Средние калории за тренировку: {(calories / count):.0f}")
                    print(f"Любимый тип тренировки: ходьба\n")
    if count == 0:
        print(f"Пользователь {user_name.title()} не найден")
users = load_user_data()
workouts = load_workouts_data()
get_stats(users, workouts)
analyze_user_activity(users, workouts)
analyze_workout_types(workouts)
user_name = input("Введите имя интересующего вас пользователя: ")
find_user_workouts(users, workouts, user_name)
analyze_user(users, workouts)



