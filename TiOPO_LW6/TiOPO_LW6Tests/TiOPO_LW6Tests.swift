//
//  TiOPO_LW6Tests.swift
//  TiOPO_LW6Tests
//
//  Created by Никита Киселев on 09.10.2025.
//

import XCTest
@testable import TiOPO_LW6

final class ConvertatorTests: XCTestCase {
    
    var testData: [(binNumber: String, hexNumber: String)]!
    
    override func setUp() {
        testData = []
        super.setUp()
    }
    
    override func tearDown() {
        testData.removeAll()
        super.tearDown()
    }
    
    func test_simpleNumbers() {
        testData = [
            ("1001", "9"),
            ("1010", "A"),
            ("1011", "B"),
            ("1100", "C"),
            ("1101", "D"),
            ("1110", "E"),
            ("1111", "F"),
        ]
        for item in testData {
            XCTAssertEqual(Convertator.contert2to16(binNumber: item.binNumber), item.hexNumber)
        }
    }
    
    func test_simpleNumber() {
        let binNum = "110111101"
        let hexNum = Convertator.contert2to16(binNumber: binNum)
        XCTAssertEqual(hexNum, "1BD")
    }
    
    func test_nonExistNumber() {
        let binNum = "101010i01010"
        let hexNum = Convertator.contert2to16(binNumber: binNum)
        XCTAssertEqual(hexNum, "nil")
    }
    
    func test_numberOverflow() {
        let binNum = "111111111111111111111111111111111111111111111111111111111111111111"
        let hexNum = Convertator.contert2to16(binNumber: binNum)
        XCTAssertEqual(hexNum, "nil")
    }
    
}


//struct TiOPO_LW6Tests {
//
//    @Test func example() async throws {
//        // Write your test here and use APIs like `#expect(...)` to check expected conditions.
//    }
//
//}
