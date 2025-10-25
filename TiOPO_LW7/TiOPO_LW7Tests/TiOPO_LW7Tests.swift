//
//  TiOPO_LW7Tests.swift
//  TiOPO_LW7Tests
//
//  Created by Никита Киселев on 09.10.2025.
//

import XCTest
@testable import TiOPO_LW7


final class IntSinglyLinkedListDequeueTests: XCTestCase {

    var intDequeue: SinglyLinkedListDequeue<Int>!

    override func setUp() {
        super.setUp()
        intDequeue = SinglyLinkedListDequeue<Int>() // Создаем новый дек перед каждым тестом
    }

    override func tearDown() {
        intDequeue = nil // Очищаем дек после каждого теста
        super.tearDown()
    }

    func testIsEmptyInitially() {
        XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым при инициализации.")
        XCTAssertEqual(intDequeue.count(), 0, "Количество элементов должно быть 0 при инициализации.")
    }

    func testPushFrontAndGetFront() {
        intDequeue.pushFront(value: 10)
        XCTAssertFalse(intDequeue.isEmpty(), "Дек не должен быть пустым после pushFront.")
        XCTAssertEqual(intDequeue.count(), 1, "Количество элементов должно быть 1 после pushFront.")
        XCTAssertEqual(intDequeue.getFront(), 10, "getFront должен возвращать 10 после pushFront(10).")
        XCTAssertEqual(intDequeue.getBack(), 10, "getBack должен возвращать 10, если есть только один элемент.")
    }

    func testPushBackAndGetBack() {
        intDequeue.pushBack(value: 20)
        XCTAssertFalse(intDequeue.isEmpty(), "Дек не должен быть пустым после pushBack.")
        XCTAssertEqual(intDequeue.count(), 1, "Количество элементов должно быть 1 после pushBack.")
        XCTAssertEqual(intDequeue.getBack(), 20, "getBack должен возвращать 20 после pushBack(20).")
        XCTAssertEqual(intDequeue.getFront(), 20, "getFront должен возвращать 20, если есть только один элемент.")
    }

    func testPushFrontAndPushBack() {
        intDequeue.pushFront(value: 5)
        intDequeue.pushBack(value: 15)
        XCTAssertEqual(intDequeue.getFront(), 5, "getFront должен возвращать первый добавленный элемент (5).")
        XCTAssertEqual(intDequeue.getBack(), 15, "getBack должен возвращать последний добавленный элемент (15).")
        XCTAssertEqual(intDequeue.count(), 2, "Количество элементов должно быть 2.")
    }

    func testPopFront() {
        intDequeue.pushBack(value: 10)
        intDequeue.pushBack(value: 20)
        XCTAssertEqual(intDequeue.count(), 2)

        let poppedValue1 = intDequeue.popFront()
        XCTAssertEqual(poppedValue1, 10, "popFront должен вернуть 10.")
        XCTAssertEqual(intDequeue.count(), 1, "Количество элементов должно быть 1.")
        XCTAssertEqual(intDequeue.getFront(), 20, "getFront должен вернуть 20.")
        XCTAssertEqual(intDequeue.getBack(), 20, "getBack должен вернуть 20 (оставшийся элемент).")
        XCTAssertFalse(intDequeue.isEmpty(), "Дек не должен быть пустым.")

        let poppedValue2 = intDequeue.popFront()
        XCTAssertEqual(poppedValue2, 20, "popFront должен вернуть 20.")
        XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым после удаления всех элементов.")
        XCTAssertEqual(intDequeue.count(), 0, "Количество элементов должно быть 0.")
        XCTAssertNil(intDequeue.getFront(), "getFront должен вернуть nil для пустого дека.")
        XCTAssertNil(intDequeue.getBack(), "getBack должен вернуть nil для пустого дека.")

        XCTAssertNil(intDequeue.popFront(), "popFront должен вернуть nil, когда дек пуст.")
    }

    func testPopBack() {
        intDequeue.pushBack(value: 30)
        intDequeue.pushBack(value: 40)
        XCTAssertEqual(intDequeue.count(), 2)

        let poppedValue1 = intDequeue.popBack()
        XCTAssertEqual(poppedValue1, 40, "popBack должен вернуть 40.")
        XCTAssertEqual(intDequeue.count(), 1, "Количество элементов должно быть 1.")
        XCTAssertEqual(intDequeue.getBack(), 30, "getBack должен вернуть 30.")
        XCTAssertEqual(intDequeue.getFront(), 30, "getFront должен вернуть 30 (оставшийся элемент).")
        XCTAssertFalse(intDequeue.isEmpty(), "Дек не должен быть пустым.")

        let poppedValue2 = intDequeue.popBack()
        XCTAssertEqual(poppedValue2, 30, "popBack должен вернуть 30.")
        XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым после удаления всех элементов.")
        XCTAssertEqual(intDequeue.count(), 0, "Количество элементов должно быть 0.")
        XCTAssertNil(intDequeue.getFront(), "getFront должен вернуть nil для пустого дека.")
        XCTAssertNil(intDequeue.getBack(), "getBack должен вернуть nil для пустого дека.")

        XCTAssertNil(intDequeue.popBack(), "popBack должен вернуть nil, когда дек пуст.")
    }
    
    func testClear() {
        intDequeue.pushBack(value: 1)
        intDequeue.pushFront(value: 2)
        intDequeue.pushBack(value: 3)

        intDequeue.clear()
        XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым после clear().")
        XCTAssertEqual(intDequeue.count(), 0, "Количество элементов должно быть 0 после clear().")
        XCTAssertNil(intDequeue.getFront(), "getFront должен вернуть nil после clear().")
        XCTAssertNil(intDequeue.getBack(), "getBack должен вернуть nil после clear().")
    }

    func testGetFrontAndBackOnEmptyDequeue() {
        XCTAssertNil(intDequeue.getFront(), "getFront должен вернуть nil для пустого дека.")
        XCTAssertNil(intDequeue.getBack(), "getBack должен вернуть nil для пустого дека.")
    }

    func testPushFrontPopBackMix() {
        intDequeue.pushFront(value: 1) // [1]
        intDequeue.pushBack(value: 2)  // [1, 2]
        intDequeue.pushFront(value: 0) // [0, 1, 2]
        XCTAssertEqual(intDequeue.count(), 3)
        XCTAssertEqual(intDequeue.getFront(), 0)
        XCTAssertEqual(intDequeue.getBack(), 2)


        XCTAssertEqual(intDequeue.popBack(), 2, "popBack должен удалить 2.") // [0, 1]
        XCTAssertEqual(intDequeue.count(), 2)
        XCTAssertEqual(intDequeue.getBack(), 1, "getBack должен вернуть 1.")
        XCTAssertEqual(intDequeue.getFront(), 0, "getFront должен вернуть 0.")

        XCTAssertEqual(intDequeue.popBack(), 1, "popBack должен удалить 1.") // [0]
        XCTAssertEqual(intDequeue.count(), 1)
        XCTAssertEqual(intDequeue.getBack(), 0, "getBack должен вернуть 0.")
        XCTAssertEqual(intDequeue.getFront(), 0, "getFront должен вернуть 0.")

        XCTAssertEqual(intDequeue.popBack(), 0, "popBack должен удалить 0.") // []
        XCTAssertTrue(intDequeue.isEmpty())
    }

    func testPushBackPopFrontMix() {
        intDequeue.pushBack(value: 1)  // [1]
        intDequeue.pushFront(value: 2) // [2, 1]
        intDequeue.pushBack(value: 3)  // [2, 1, 3]
        XCTAssertEqual(intDequeue.count(), 3)
        XCTAssertEqual(intDequeue.getFront(), 2)
        XCTAssertEqual(intDequeue.getBack(), 3)

        XCTAssertEqual(intDequeue.popFront(), 2, "popFront должен удалить 2.") // [1, 3]
        XCTAssertEqual(intDequeue.count(), 2)
        XCTAssertEqual(intDequeue.getFront(), 1, "getFront должен вернуть 1.")
        XCTAssertEqual(intDequeue.getBack(), 3, "getBack должен вернуть 3.")

        XCTAssertEqual(intDequeue.popFront(), 1, "popFront должен удалить 1.") // [3]
        XCTAssertEqual(intDequeue.count(), 1)
        XCTAssertEqual(intDequeue.getFront(), 3, "getFront должен вернуть 3.")
        XCTAssertEqual(intDequeue.getBack(), 3, "getBack должен вернуть 3.")
        
        XCTAssertEqual(intDequeue.popFront(), 3, "popFront должен удалить 3.") // []
        XCTAssertTrue(intDequeue.isEmpty())
    }

    func testMultiplePushPop() {
      intDequeue.pushFront(value: 1) // [1]
      intDequeue.pushBack(value: 2)  // [1, 2]
      XCTAssertEqual(intDequeue.popFront(), 1, "popFront должен вернуть 1.")
      XCTAssertEqual(intDequeue.popBack(), 2, "popBack должен вернуть 2.")
      XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым.")
      XCTAssertEqual(intDequeue.count(), 0)

      intDequeue.pushBack(value: 3) // [3]
      intDequeue.pushFront(value: 4) // [4, 3]
      XCTAssertEqual(intDequeue.popBack(), 3, "popBack должен вернуть 3.")
      XCTAssertEqual(intDequeue.popFront(), 4, "popFront должен вернуть 4.")
      XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым.")
      XCTAssertEqual(intDequeue.count(), 0)
    }

    func testLargeNumberofOperations() {
      for i in 1...100 {
          intDequeue.pushBack(value: i)
      }
      XCTAssertEqual(intDequeue.count(), 100, "Дек должен содержать 100 элементов.")
      XCTAssertEqual(intDequeue.getFront(), 1)
      XCTAssertEqual(intDequeue.getBack(), 100)

      for i in 1...50 {
          XCTAssertEqual(intDequeue.popFront(), i, "popFront должен удалить элементы в правильном порядке.")
      }
      XCTAssertEqual(intDequeue.count(), 50, "Дек должен содержать 50 элементов.")
      XCTAssertEqual(intDequeue.getFront(), 51)
      XCTAssertEqual(intDequeue.getBack(), 100)

      for i in 101...150 {
          intDequeue.pushFront(value: i) // Добавляем 50 элементов спереди
      }
      XCTAssertEqual(intDequeue.count(), 100, "Дек должен снова содержать 100 элементов.")
      XCTAssertEqual(intDequeue.getFront(), 150) // Последний добавленный спереди
      XCTAssertEqual(intDequeue.getBack(), 100)  // Старый хвост

      intDequeue.clear()
      XCTAssertTrue(intDequeue.isEmpty(), "Дек должен быть пустым после clear().")
      XCTAssertEqual(intDequeue.count(), 0, "Количество элементов должно быть 0 после clear().")
    }
}


final class StringSinglyLinkedListDequeueTests: XCTestCase {

    var stringDequeue: SinglyLinkedListDequeue<String>!

    override func setUp() {
        super.setUp()
        stringDequeue = SinglyLinkedListDequeue<String>()
    }

    override func tearDown() {
        stringDequeue = nil
        super.tearDown()
    }

    func testIsEmptyInitially() {
        XCTAssertTrue(stringDequeue.isEmpty())
        XCTAssertEqual(stringDequeue.count(), 0)
    }

    func testPushFrontAndGetFront() {
        stringDequeue.pushFront(value: "hello")
        XCTAssertFalse(stringDequeue.isEmpty())
        XCTAssertEqual(stringDequeue.count(), 1)
        XCTAssertEqual(stringDequeue.getFront(), "hello")
        XCTAssertEqual(stringDequeue.getBack(), "hello")
    }

    func testPushBackAndGetBack() {
        stringDequeue.pushBack(value: "world")
        XCTAssertFalse(stringDequeue.isEmpty())
        XCTAssertEqual(stringDequeue.count(), 1)
        XCTAssertEqual(stringDequeue.getBack(), "world")
        XCTAssertEqual(stringDequeue.getFront(), "world")
    }

    func testPushFrontAndPushBack() {
        stringDequeue.pushFront(value: "a")
        stringDequeue.pushBack(value: "b")
        XCTAssertEqual(stringDequeue.getFront(), "a")
        XCTAssertEqual(stringDequeue.getBack(), "b")
        XCTAssertEqual(stringDequeue.count(), 2)
    }

    func testPopFront() {
        stringDequeue.pushBack(value: "first")
        stringDequeue.pushBack(value: "second")

        let poppedValue1 = stringDequeue.popFront()
        XCTAssertEqual(poppedValue1, "first")
        XCTAssertEqual(stringDequeue.count(), 1)
        XCTAssertEqual(stringDequeue.getFront(), "second")
        XCTAssertEqual(stringDequeue.getBack(), "second")

        let poppedValue2 = stringDequeue.popFront()
        XCTAssertEqual(poppedValue2, "second")
        XCTAssertTrue(stringDequeue.isEmpty())
        XCTAssertEqual(stringDequeue.count(), 0)

        XCTAssertNil(stringDequeue.popFront())
    }

    func testPopBack() {
        stringDequeue.pushBack(value: "third")
        stringDequeue.pushBack(value: "fourth")

        let poppedValue1 = stringDequeue.popBack()
        XCTAssertEqual(poppedValue1, "fourth")
        XCTAssertEqual(stringDequeue.count(), 1)
        XCTAssertEqual(stringDequeue.getBack(), "third")
        XCTAssertEqual(stringDequeue.getFront(), "third")


        let poppedValue2 = stringDequeue.popBack()
        XCTAssertEqual(poppedValue2, "third")
        XCTAssertTrue(stringDequeue.isEmpty())
        XCTAssertEqual(stringDequeue.count(), 0)

        XCTAssertNil(stringDequeue.popBack())
    }

    func testClear() {
        stringDequeue.pushBack(value: "x")
        stringDequeue.pushFront(value: "y")
        stringDequeue.pushBack(value: "z")

        stringDequeue.clear()
        XCTAssertTrue(stringDequeue.isEmpty())
        XCTAssertEqual(stringDequeue.count(), 0)
        XCTAssertNil(stringDequeue.getFront())
        XCTAssertNil(stringDequeue.getBack())
    }

    func testGetFrontAndBackOnEmptyDequeue() {
        XCTAssertNil(stringDequeue.getFront())
        XCTAssertNil(stringDequeue.getBack())
    }

    func testPushFrontPopBackMix() {
        stringDequeue.pushFront(value: "one")
        stringDequeue.pushBack(value: "two")
        stringDequeue.pushFront(value: "zero")
        XCTAssertEqual(stringDequeue.count(), 3)
        XCTAssertEqual(stringDequeue.getFront(), "zero")
        XCTAssertEqual(stringDequeue.getBack(), "two")

        XCTAssertEqual(stringDequeue.popBack(), "two")
        XCTAssertEqual(stringDequeue.count(), 2)
        XCTAssertEqual(stringDequeue.getBack(), "one")
        XCTAssertEqual(stringDequeue.getFront(), "zero")
    }

    func testPushBackPopFrontMix() {
        stringDequeue.pushBack(value: "uno")
        stringDequeue.pushFront(value: "dos")
        stringDequeue.pushBack(value: "tres")
        XCTAssertEqual(stringDequeue.count(), 3)
        XCTAssertEqual(stringDequeue.getFront(), "dos")
        XCTAssertEqual(stringDequeue.getBack(), "tres")

        XCTAssertEqual(stringDequeue.popFront(), "dos")
        XCTAssertEqual(stringDequeue.count(), 2)
        XCTAssertEqual(stringDequeue.getFront(), "uno")
        XCTAssertEqual(stringDequeue.getBack(), "tres")
    }

    func testMultiplePushPop() {
      stringDequeue.pushFront(value: "alpha")
      stringDequeue.pushBack(value: "beta")
      XCTAssertEqual(stringDequeue.popFront(), "alpha")
      XCTAssertEqual(stringDequeue.popBack(), "beta")
      XCTAssertTrue(stringDequeue.isEmpty())
    }

    func testLargeNumberofOperations() {
      for i in 1...50 {
        stringDequeue.pushBack(value: "Item \(i)")
      }
      XCTAssertEqual(stringDequeue.count(), 50)
      XCTAssertEqual(stringDequeue.getFront(), "Item 1")
      XCTAssertEqual(stringDequeue.getBack(), "Item 50")


      for i in 1...25 {
          XCTAssertEqual(stringDequeue.popFront(), "Item \(i)")
      }
      XCTAssertEqual(stringDequeue.count(), 25)
      XCTAssertEqual(stringDequeue.getFront(), "Item 26")
      XCTAssertEqual(stringDequeue.getBack(), "Item 50")

      for i in 51...75 {
          stringDequeue.pushFront(value: "New Item \(i)")
      }
      XCTAssertEqual(stringDequeue.count(), 50)
      XCTAssertEqual(stringDequeue.getFront(), "New Item 75")
      XCTAssertEqual(stringDequeue.getBack(), "Item 50")


      stringDequeue.clear()
      XCTAssertTrue(stringDequeue.isEmpty())
      XCTAssertEqual(stringDequeue.count(), 0)
    }
}


//struct TiOPO_LW7Tests {
//
//    @Test func example() async throws {
//        // Write your test here and use APIs like `#expect(...)` to check expected conditions.
//    }
//
//}
