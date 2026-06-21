#include <iostream>

// Узел списка
struct Node {
    int data;
    Node* next;
    Node* prev;
};

// Глобальный указатель на голову списка
Node* head = nullptr;

//экспортируемые функции
extern "C" {
    // Добавление
    void add_element(int val, bool to_front) {
        Node* newNode = new Node{val, nullptr, nullptr};
        if (!head) {
            head = newNode;
            head->next = head;
            head->prev = head;
        } else {
            Node* tail = head->prev;
            tail->next = newNode;
            newNode->prev = tail;
            newNode->next = head;
            head->prev = newNode;
            if (to_front) head = newNode;
        }
    }

    // Удаление первого вхождения
    bool remove_element(int val) {
        if (!head) return false;
        Node* curr = head;
        Node* target = nullptr;
        do {
            if (curr->data == val) {
                target = curr;
                break;
            }
            curr = curr->next;
        } while (curr != head);

        if (!target) return false;

        if (target->next == target) {
            head = nullptr;
        } else {
            target->prev->next = target->next;
            target->next->prev = target->prev;
            if (target == head) head = target->next;
        }
        delete target;
        return true;
    }

    // Вспомогательные функции для получения данных в Python
    int get_list_size() {
        if (!head) return 0;
        int count = 0;
        Node* curr = head;
        do {
            count++;
            curr = curr->next;
        } while (curr != head);
        return count;
    }

    void fill_array(int* arr) {
        if (!head) return;
        Node* curr = head;
        int i = 0;
        do {
            arr[i++] = curr->data;
            curr = curr->next;
        } while (curr != head);
    }
}