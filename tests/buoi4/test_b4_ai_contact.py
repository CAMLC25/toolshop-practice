"""Buoi 4 - B4.6: Contact form validation tests using ContactPage."""
import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
def test_b4_6_contact_without_subject_shows_required_error(page):
    """Goal: subject is mandatory on contact form.
    Precondition: all fields except subject are filled.
    Expected: error message 'Subject is required' is displayed.
    """
    contact = ContactPage(page).open()
    contact.first_name.fill("QA")
    contact.last_name.fill("Bot")
    contact.email.fill("qa-bot@example.com")
    contact.message.fill("This is a test message with more than fifty characters to pass length validation.")
    contact.submit()
    expect(contact.errors).to_have_text("Subject is required")


@pytest.mark.ui
def test_b4_6_contact_non_empty_attachment_shows_error(page, tmp_path):
    """Goal: contact form only accepts empty (0-byte) attachments.
    Precondition: a non-empty .txt file created via tmp_path.
    Expected: error message 'File should be empty.' is displayed.
    """
    non_empty = tmp_path / "sample.txt"
    non_empty.write_text("not empty", encoding="utf-8")

    contact = ContactPage(page).open()
    contact.fill_form(
        first="QA",
        last="Bot",
        email="qa-bot@example.com",
        subject="Customer service",
        message="This is a test message with more than fifty characters to pass length validation.",
    )
    contact.attach(non_empty)
    contact.submit()
    expect(contact.errors).to_have_text("File should be empty.")
