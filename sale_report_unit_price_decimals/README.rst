.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

================================
Sale Report Unit Price Decimals
================================

* Limits the number of decimals shown on unit prices in the Sale Order,
  Quotation and Pro-forma PDF prints.

Configuration
=============
* Sale > Configuration > Settings > "Sale Report Unit Price Decimals".
* The value is per company and must be between 0 and 6 (0 prints whole numbers).
* Uncheck the leading checkbox to disable the override entirely; the report then
  falls back to the default "Product Price" decimal precision (core behavior).

Usage
=====
* Install the module from Apps
* Print a Quotation or Sale Order; the Unit Price column now shows the
  configured number of decimals

Known issues / Roadmap
======================

Credits
=======

Contributors
------------

* Joonas Lahtinen <joonas.lahtinen@futural.fi>

Maintainer
----------

.. image:: http://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: http://futural.fi/

This module is maintained by Futural Oy
