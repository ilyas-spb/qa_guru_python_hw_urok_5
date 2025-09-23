from selene import browser, be, have, command
import os
from time import sleep

def test_registration_form(open_browser):
    browser.element('#firstName').type('ilyas')
    browser.element('#lastName').type('jafarov')
    browser.element('#userEmail').type('ilyas@example.ru')
    browser.element('[for="gender-radio-1"]').click()
    browser.element('#userNumber').type('88001112233')
    browser.element('#dateOfBirthInput').click()
    browser.element('[class="react-datepicker__year-select"]').element('option[value="1985"]').click()
    browser.element('[class="react-datepicker__month-select"]').element('option[value="0"]').click()
    browser.element('[class="react-datepicker__day react-datepicker__day--011"]').click()
    browser.element('#subjectsInput').type('hindi').press_enter()
    browser.element('[for="hobbies-checkbox-1"]').click()
    browser.element('[for="hobbies-checkbox-3"]').click()
    browser.element('#uploadPicture').send_keys(r'C:\Users\ilyas\PycharmProjects\qa_guru_python_hw_urok_5\photo.jpg')
    browser.element('#currentAddress').type('example street')

    browser.element('#state').perform(command.js.scroll_into_view)
    browser.element('#state').with_(timeout=10).should(be.clickable).click()

    browser.element('#state').click()
    browser.element('[id=react-select-3-input]').type('Haryana').press_enter()
    browser.element('#city').click()
    browser.element('[id=react-select-4-input]').type('Karnal').press_enter()

    browser.element('#submit').click()

    browser.element('.table-responsive').all('tr').should(have.exact_texts(
        'Label Values',
        'Student Name ilyas jafarov',
        'Student Email ilyas@example.ru',
        'Gender Male',
        'Mobile 8800111223',
        'Date of Birth 11 January,1985',
        'Subjects Hindi',
        'Hobbies Sports, Music',
        'Picture photo.jpg',
        'Address example street',
        'State and City Haryana Karnal'
))









