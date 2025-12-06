from pathlib import Path

from selene import browser, by, have


def test_student_registration_form_selene():
    browser.open('https://demoqa.com/automation-practice-form')

    browser.element('#firstName').type('Ivan')
    browser.element('#lastName').type('Ivanov')
    browser.element('#userEmail').type('Ivanov@example.com')

    browser.element('label[for=gender-radio-1]').click()

    browser.element('#userNumber').type('1234567890')

    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click().element(by.text('January')).click()
    browser.element('.react-datepicker__year-select').click().element(by.text('2000')).click()
    browser.element('[aria-label="Choose Saturday, January 1st, 2000"]').click()

    browser.element('#subjectsInput').type('Computer Science').press_enter()

    browser.element('label[for=hobbies-checkbox-1]').click()
    browser.element('label[for=hobbies-checkbox-3]').click()

    picture_path = str(Path(__file__).parent.parent.joinpath('picture', "picture.png").resolve())
    browser.element('#uploadPicture').set_value(picture_path)

    browser.element('#currentAddress').type('Russia,Moscow')
    browser.element('#react-select-3-input').type('Uttar Pradesh').press_enter()
    browser.element('#react-select-4-input').type('Agra').press_enter()

    browser.element('#submit').click()

    browser.element('#example-modal-sizes-title-lg').should(have.text("Thanks for submitting the form"))

    browser.all('.table.table-dark tbody tr td:nth-child(2) ').should(
        have.exact_texts('Ivan Ivanov',
                         'Ivanov@example.com',
                         'Male',
                         '1234567890',
                         '01 January,2000',
                         'Computer Science',
                         'Sports, Music',
                         'picture.png',
                         'Russia,Moscow',
                         'Uttar Pradesh Agra'))
