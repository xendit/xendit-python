import unittest

from xendit.exceptions import ApiValueError
from xendit.payment_request.model.payment_request_action import (
    PaymentRequestAction,
)


class TestPaymentRequestAction(unittest.TestCase):
    def test_accepts_null_url_type(self):
        # SHOPEEPAY payment requests can return a null url_type.
        action = PaymentRequestAction(
            action="PRESENT_TO_CUSTOMER",
            url_type=None,
            method=None,
            url=None,
            qr_code=None,
        )

        self.assertIsNone(action.url_type)

    def test_rejects_unknown_url_type(self):
        with self.assertRaises(ApiValueError):
            PaymentRequestAction(
                action="PRESENT_TO_CUSTOMER",
                url_type="BOGUS",
                method=None,
                url=None,
                qr_code=None,
            )


if __name__ == "__main__":
    unittest.main()
