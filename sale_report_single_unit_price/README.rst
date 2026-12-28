.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=============================
Sale Report Single Unit Price
=============================

* Shows the price of one unit of the product below the Unit Price in the
  sale order PDF, e.g. "1,36 / Kpl" for one can when the line sells a
  24 pack. It is shown the same way as core shows the quantity in the
  product's own unit, and only on lines sold in another unit than the
  product's own.
* The price is the order line's unit price (so price lists and manually set
  prices apply) converted from the line's unit of measure to the product's
  own unit. 
* Like the printed Unit Price, it includes surcharges (negative
  discounts) but not discounts.
* Adds a configuration option to enable or disable the single unit price
  visibility in the sale order PDF.

Configuration
=============
* Sales > Configuration > Settings > Quotations & Orders > Single Unit Price
  On Sale Order Print
* The option is disabled by default, enable it per company.

Usage
=====
* Sell a product in a unit other than its own, and then print an order
  confirmation PDF as usual.
  

Known issues / Roadmap
======================
\-

Credits
=======

Contributors
------------

* Joonas Lahtinen <joonas.lahtinen@futural.fi>
* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: http://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: http://futural.fi/

This module is maintained by Futural Oy