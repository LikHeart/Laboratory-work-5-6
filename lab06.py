import sys


class DraftComputer:
    components: list[str] = []  # noqa: RUF012

    def __init__(self, name):
        self.name = name


first = DraftComputer("Учебный ПК")
second = DraftComputer("Сервер")
first.components.append("SSD")
print(first.components)
print(second.components)
print(first.components is second.components)
print("--------------")


class DraftComputerFixed:
    def __init__(self, name):
        self.name = name
        self.components: list[str] = []

    def add_component(self, component):
        self.components.append(component)


one = DraftComputerFixed("Учебный ПК")
one.add_component("SSD")
two = DraftComputerFixed("Сервер")
DraftComputerFixed.add_component(two, "SSD")
print(one.components)
print(two.components)
print(one.__dict__)
two.__dict__["room"] = "202"
print(two.__dict__)
print(one.__dict__)
saved = one.components
one.add_component("CCD")
print(saved)

print("----------------")


class Computer:
    """
    Сигнатура: Computer(name: str, memory_gb: int)
    Получает: имя (непустое) и объём ОЗУ (int > 0); components — свой пустой список.
    Допустимое состояние: name != "", memory_gb > 0, components — уникальные непустые str.
    Возвращает: add_component добавляет component в components
    Пример: c = Computer("ПК", 16); c.add_component("SSD") -> components == ["SSD"].
    """

    def __init__(self, name: str, memory_gb: int) -> None:
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("name должно быть непустой строкой")
        if isinstance(memory_gb, bool) or not isinstance(memory_gb, int):
            raise TypeError("memory_gb должно быть int")
        if memory_gb <= 0:
            raise ValueError("memory_gb должно быть > 0")
        self.name: str = name.strip()
        self._memory_gb: int = memory_gb
        self._components: list[str] = []

    @property
    def memory_gb(self) -> int:
        return self._memory_gb

    @memory_gb.setter
    def memory_gb(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("memory_gb должно быть int")
        if value <= 0:
            raise ValueError("memory_gb должно быть > 0")
        self._memory_gb = value

    @property
    def components(self) -> tuple[str, ...]:
        return tuple(self._components)

    def __getitem__(self, index: int) -> str:
        if not isinstance(index, int):
            raise TypeError("index должно быть int")
        return self._components[index]

    def __len__(self) -> int:
        return len(self._components)

    def add_component(self, component: str) -> None:
        if not isinstance(component, str):
            raise TypeError("component должно быть str")
        if component.strip() == "":
            raise ValueError("component не может быть пустым")
        self._components.append(component.strip())

    def __str__(self) -> str:
        return (
            f"{self.name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"
        )

    def add_unique_component(self, component: str) -> bool:
        if not isinstance(component, str):
            raise TypeError("component должно быть str")
        if component.strip() == "":
            raise ValueError("component не может быть пустым")
        if component.strip() in self._components:
            return False
        self._components.append(component.strip())
        return True


comp = Computer("Ноутбук", 16)

print(comp.name)
print(comp.memory_gb)
comp.add_component("SSD")
print(comp.components)
comp.add_component("CCD")
print(str(comp))
print(len(comp))
print(comp[0])
print("-----------")
print(comp.components)
print(comp.add_unique_component("SSD"))
print(comp.add_unique_component("Wife"))
print(comp.components)
print("-----------")


def test_create_and_normalize() -> None:
    pc = Computer("  Учебный ПК  ", 16)
    assert pc.name == "Учебный ПК"
    assert pc.memory_gb == 16
    assert pc.components == ()
    assert len(pc) == 0


def test_instance_independence() -> None:
    pc1 = Computer("ПК1", 16)
    pc2 = Computer("ПК2", 32)
    pc1.add_component("SSD")
    assert pc1.components == ("SSD",)
    assert pc2.components == ()
    pc2.add_component("GPU")
    assert pc1.components == ("SSD",)
    assert pc2.components == ("GPU",)


def test_add_and_snapshot() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("SSD")
    pc.add_component(" GPU ")
    saved = pc.components
    assert saved == ("SSD", "SSD", "GPU")
    pc.add_component("Wi-Fi")
    assert saved == ("SSD", "SSD", "GPU")
    assert pc.components == ("SSD", "SSD", "GPU", "Wi-Fi")


def test_str_len_getitem() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("GPU")
    assert str(pc) == "ПК: 16 ГБ, компонентов: 2"
    assert len(pc) == 2
    assert pc[0] == "SSD"
    assert pc[-1] == "GPU"
    try:
        pc[2]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError")
    empty_pc = Computer("Пустой", 8)
    try:
        empty_pc[0]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError")


def test_memory_setter_valid() -> None:
    pc = Computer("ПК", 8)
    pc.memory_gb = 32
    assert pc.memory_gb == 32


def test_memory_invalid() -> None:
    pc = Computer("ПК", 16)
    for bad_int in (0, -5):
        try:
            pc.memory_gb = bad_int
        except ValueError:
            pass
        else:
            raise AssertionError("Ожидалось исключение ValueError")
        assert pc.memory_gb == 16
    for bad_val in ("32", True):
        try:
            pc.memory_gb = bad_val  # type: ignore[assignment]
        except TypeError:
            pass
        else:
            raise AssertionError("Ожидалось исключение TypeError")
        assert pc.memory_gb == 16

    try:
        Computer("ПК", 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        Computer("ПК", -1)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        Computer("ПК", True)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")
    try:
        Computer("ПК", "16")  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")


def test_invalid_strings() -> None:
    for bad_name in ("", "   "):
        try:
            Computer(bad_name, 16)
        except ValueError:
            pass
        else:
            raise AssertionError("Ожидалось исключение ValueError")
    pc = Computer("ПК", 16)
    try:
        pc.add_component("")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        pc.add_component("   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    try:
        pc.add_component(123)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")
    assert pc.components == ()


def test_components_readonly() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    try:
        pc.components = ("GPU",)  # type: ignore[misc]
    except AttributeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение AttributeError")
    assert pc.components == ("SSD",)


def test_add_unique_component_main() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("SSD")
    pc.add_component("GPU")
    assert pc.add_unique_component("SSD") is False
    assert pc.components == ("SSD", "GPU")
    assert pc.add_unique_component("Wi-Fi") is True
    assert pc.components == ("SSD", "GPU", "Wi-Fi")
    assert pc.add_unique_component("Wi-Fi") is False
    assert pc.components == ("SSD", "GPU", "Wi-Fi")
    assert pc.add_unique_component("SSD") is False
    assert pc.components == ("SSD", "GPU", "Wi-Fi")


def test_add_unique_component_edge() -> None:
    pc = Computer("ПК", 16)
    assert pc.add_unique_component("SSD") is True
    assert pc.components == ("SSD",)

    empty_pc = Computer("Пустой", 8)
    assert empty_pc.add_unique_component("GPU") is True
    assert empty_pc.components == ("GPU",)

    assert pc.add_unique_component("SSD") is False
    assert pc.components == ("SSD",)

    try:
        pc.add_unique_component("")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    assert pc.components == ("SSD",)

    try:
        pc.add_unique_component("   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось исключение ValueError")
    assert pc.components == ("SSD",)

    try:
        pc.add_unique_component(123)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось исключение TypeError")
    assert pc.components == ("SSD",)


test_create_and_normalize()
test_instance_independence()
test_add_and_snapshot()
test_str_len_getitem()
test_memory_setter_valid()
test_memory_invalid()
test_invalid_strings()
test_components_readonly()
test_add_unique_component_main()
test_add_unique_component_edge()


class RegularPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


Regular = RegularPoint(4, 15)
Slotted = SlottedPoint(6, 4)
print(Slotted.x)
Slotted.x = 3
print(Slotted.x)
try:
    Slotted.xx = 3  # type: ignore[attr-defined]
except AttributeError:
    print(AttributeError.name)

try:
    print(Slotted.__dict__)
except AttributeError:
    print(AttributeError.name)

Slotted.x = "3"
print(Slotted.x)
print(f"normal: {sys.getsizeof(Regular)} and dict: {sys.getsizeof(Regular.__dict__)}")
print(f"normal: {sys.getsizeof(Slotted)}")
