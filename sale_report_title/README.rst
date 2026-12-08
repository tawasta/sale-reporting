.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

==================================
Different Sale Order Report Titles
==================================

Set different report title for sale print based on SO status:

* Pro-Forma Invoice
* Quotation
* Confirmation of order

The titles of the quotation and the order confirmation and the heading can be
adjusted per company in the sales settings.

Configuration
=============
Go to Sales > Configuration > Settings > Sale Order Reports:

* Quotation Report Title: title of the print of a quotation (draft or sent
  order), translatable. Leave it empty to use the title Quotation.
* Order Confirmation Report Title: title of the print of a confirmed order,
  translatable. Leave it empty to use the title Confirmation of order.
* Hide Sale Order Report Title: hides the title from the print header.
* Hide Sale Order Report Text: hides the order number from the heading of the
  print.
* Hide Sale Order Report Name: hides the document name, such as "Order #",
  from the heading of the print.

All options are off by default.

The titles use the language of the customer. Translate an own title for each
language of the customers with the translation button of the field, otherwise
the value of the English version is used. The pro-forma invoice always uses
the title Pro-Forma Invoice.

The settings fields are created when the server restarts, so a deployment that
restarts the server before updating the module keeps working until the update.

Usage
=====
* Just print a Sale Order PDF

Known issues / Roadmap
======================
\-

Credits
=======

Contributors
------------

* Timo Kekäläinen <timo.kekalainen@futural.fi>
* Timo Talvitie <timo.talvitie@futural.fi>
* Valtteri Lattu <valtteri.lattu@futural.fi>

Maintainer
----------

.. image:: http://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: http://futural.fi/

This module is maintained by Futural Oy
