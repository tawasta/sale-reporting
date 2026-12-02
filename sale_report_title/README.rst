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

The print title and the heading can be adjusted per company in the sales
settings.

Configuration
=============
Go to Sales > Configuration > Settings > Sale Order Reports:

* Sale Order Report Title: one title for all sale prints, translatable. The
  print uses the language of the customer. Leave it empty to use the title
  based on the order status.
* Hide Sale Order Report Title: hides the title from the print header.
* Hide Sale Order Report Text: hides the order number from the heading of the
  print.
* Hide Sale Order Report Name: hides the document name, such as "Order #",
  from the heading of the print.

All options are off by default.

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
