//
//  TiOPO_LW4Tests.swift
//  TiOPO_LW4Tests
//
//  Created by Никита Киселев on 05.10.2025.
//


import XCTest
@testable import TiOPO_LW4

final class StringReplacerTests: XCTestCase {
    
    var replacer: StringReplacer!
    
    override func setUp() {
        super.setUp()
        replacer = StringReplacer()
    }
    
    override func tearDown() {
        replacer = nil
        super.tearDown()
    }
    
    // MARK: - Граничные случаи и обработка ошибок
    
    func test_replace_withEmptySearchString() {
        // Проверка условия guard !searchString.isEmpty
        let original = "Hello"
        let search = ""
        let replacement = "World"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, original, "Должно возвращать оригинальную строку, если строка поиска пуста")
    }
    
    func test_replace_emptyOriginalString() {
        // Проверка пустого originalString (главный while-цикл не выполняется)
        let original = ""
        let search = "abc"
        let replacement = "xyz"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, "", "Должно возвращать пустую строку, если исходная строка пуста")
    }
    
    // MARK: - Основные пути выполнения (покрытие веток)
    
    func test_replace_noMatch() {
        // Главный while-цикл, ни разу не попадаем в `if match`, всегда `else`.
        let original = "abcdef"
        let search = "xyz"
        let replacement = "123"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, original, "Должно возвращать оригинальную строку, если совпадений нет")
    }
    
    func test_replace_singleMatchAtBeginning() {
        // Главный while-цикл, одно совпадение в начале
        let original = "abcde"
        let search = "ab"
        let replacement = "XX"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, "XXcde", "Должно заменить подстроку в начале")
    }
    
    func test_replace_singleMatchInMiddle() {
        // Главный while-цикл, одно совпадение в середине
        let original = "axbyc"
        let search = "xb"
        let replacement = "YY"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, "aYYyc", "Должно заменить подстроку в середине")
    }
    
    func test_replace_singleMatchAtEnd() {
        // Главный while-цикл, одно совпадение в конце
        // Также проверяет `remainingLength < searchString.count` при последнем символе
        let original = "abcd"
        let search = "cd"
        let replacement = "XY"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, "abXY", "Должно заменить подстроку в конце")
    }
    
    func test_replace_multipleNonOverlappingMatches() {
        // Несколько совпадений, `if match` срабатывает несколько раз
        let original = "banana"
        let search = "an"
        let replacement = "!!"
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, "b!!!!a", "Должно заменить все непересекающиеся вхождения")
    }
    
    func test_replace_withEmptyReplacementString_deletion() {
        // Проверка удаления (замена на пустую строку)
        let original = "applepineapple"
        let search = "apple"
        let replacement = ""
        let result = replacer.replace(originalString: original, searchString: search, replacementString: replacement)
        XCTAssertEqual(result, "pine", "Должно удалять подстроку")
    }
}

//import Testing
//@testable import TiOPO_LW4
//
//struct TiOPO_LW4Tests {
//
//    @Test func example() async throws {
//        // Write your test here and use APIs like `#expect(...)` to check expected conditions.
//    }
//
//}
