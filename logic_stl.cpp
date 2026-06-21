#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <list>
#include <vector>

namespace py = pybind11;

class STLList {
private:
    std::list<int> _list_data; //сам управляет памятью
public:
    STLList() {}

    void add(int val, bool to_front) {
    if (to_front) {
        _list_data.push_front(val);
    } else {
        _list_data.push_back(val);
    }
}

    bool remove(int val) {
    if (_list_data.empty()) return false;

    // Ищем с конца списка
    for (auto it = _list_data.rbegin(); it != _list_data.rend(); ++it) {
        if (*it == val) {
            _list_data.erase(std::next(it).base()); 
            return true;
        }
    }
    return false;
}

    std::vector<int> get_data() {//передаем данные в main
        // Конвертируем std::list в std::vector для Python
        return std::vector<int>(_list_data.begin(), _list_data.end());
    }
};

PYBIND11_MODULE(logic_stl, m) {
    py::class_<STLList>(m, "STLList")
        .def(py::init<>())
        .def("add", &STLList::add)
        .def("remove", &STLList::remove)
        .def("get_data", &STLList::get_data);
}