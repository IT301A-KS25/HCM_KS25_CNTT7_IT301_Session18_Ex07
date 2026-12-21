"""Lịch hẹn khám trong ngày của Vinmec: hai giải pháp cùng giao diện, đổi giải pháp giữa chừng, đo so sánh."""
import random
import timeit


def check_code(code):
    """Có sẵn. Mã hẹn dạng VM và 4 chữ số; trả mã viết hoa."""
    c = code.strip().upper()
    if len(c) != 6 or c[:2] != "VM" or not c[2:].isdigit():
        raise ValueError("Mã hẹn phải có dạng VM và 4 chữ số")
    return c


def check_time(text):
    """Có sẵn. Giờ khám HH:MM từ 07:00 đến 17:00."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


class ScheduleV1:
    """Giải pháp 1: thêm vào cuối rồi xếp lại cả lịch. Lỗi: mã sai, mã trùng ("Mã hẹn đã có: <mã>"), giờ sai, lịch trống ("Không còn lịch hẹn")."""

    def __init__(self, items=()):
        # Tự chọn cách lưu lịch; items là các cặp (giờ, mã) đã theo thứ tự khám (dùng khi đổi giải pháp).
        self.items = []
        self.used_codes = set()

        for time_text, code in items:
            self.items.append((time_text, code))
            self.used_codes.add(code)

    def add(self, code, time_text):
        """Thêm lịch hẹn; trả vị trí (đếm từ 1) của lịch hẹn trong lịch đã xếp."""
        code = check_code(code)
        time_text = check_time(time_text)

        if code in self.used_codes:
            raise ValueError(f"Mã hẹn đã có: {code}")

        self.items.append((time_text, code))

        n = len(self.items)

        for i in range(n - 1):
            swapped = False

            for j in range(n - 1 - i):
                if self.items[j] > self.items[j + 1]:
                    self.items[j], self.items[j + 1] = self.items[j + 1], self.items[j]
                    swapped = True

            if not swapped:
                break

        self.used_codes.add(code)

        for i in range(len(self.items)):
            if self.items[i][1] == code:
                return i + 1

    def pop_next(self):
        """Lấy ra lịch hẹn sớm nhất; trả (giờ, mã)."""
        if len(self.items) == 0:
            raise ValueError("Không còn lịch hẹn")

        return self.items.pop(0)

    def snapshot(self):
        """List (giờ, mã) theo thứ tự khám (bản chép)."""
        result = []

        for item in self.items:
            result.append(item)

        return result


class ScheduleV2(ScheduleV1):
    """Giải pháp 2: cùng giao diện ScheduleV1, nhưng không được xếp lại cả lịch ở mỗi lần thêm."""

    def add(self, code, time_text):
        """Thêm lịch hẹn; trả vị trí (đếm từ 1) của lịch hẹn trong lịch đã xếp."""
        code = check_code(code)
        time_text = check_time(time_text)

        if code in self.used_codes:
            raise ValueError(f"Mã hẹn đã có: {code}")

        left = 0
        right = len(self.items)

        while left < right:
            mid = (left + right) // 2

            if self.items[mid] < (time_text, code):
                left = mid + 1
            else:
                right = mid

        self.items.insert(left, (time_text, code))

        self.used_codes.add(code)

        return left + 1



def switch(schedule, which):
    """Tạo lịch của giải pháp which ("1" hoặc "2") với đúng dữ liệu hiện có."""
    if which not in ("1", "2"):
        raise ValueError("Giải pháp phải là 1 hoặc 2")

    if which == "1":
        new_schedule = ScheduleV1(schedule.snapshot())
    else:
        new_schedule = ScheduleV2(schedule.snapshot())

    new_schedule.used_codes = set(schedule.used_codes)

    return new_schedule


def make_schedule(kind=ScheduleV2):
    """Có sẵn. Lịch mẫu 4 lịch hẹn."""
    s = kind()
    for code, time in (("VM1001", "08:30"), ("VM1002", "07:45"), ("VM1003", "10:15"), ("VM1004", "08:30")):
        s.add(code, time)
    return s


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): thêm n lịch hẹn ngẫu nhiên (hạt giống 7)."""
    rng = random.Random(7)
    rows = []

    for n in sizes:
        data = []

        for i in range(n):
            hour = rng.randint(7, 17)
            minute = rng.randint(0, 59)

            if hour == 17:
                minute = 0

            data.append((
                f"VM{i:04d}",
                f"{hour:02d}:{minute:02d}"
            ))

        def measure(kind):
            schedule = kind()

            for code, time_text in data:
                schedule.add(code, time_text)

        time_v1 = timeit.timeit(
            lambda: measure(ScheduleV1), number=1
        ) * 1000

        time_v2 = timeit.timeit(
            lambda: measure(ScheduleV2), number=1
        ) * 1000

        rows.append((n, time_v1, time_v2))

    return rows
