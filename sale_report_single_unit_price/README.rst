.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=============================
Sale Report Single Unit Price
=============================

* Adds per product unit price to SO report, e.g. the price of one can in
  a multipack of 6 cans, for example. The price is the order line's unit
  price (so price lists and manually set prices apply) converted from the
  line's unit of measure to the product's own unit, before discounts.
* Adds a configuration option to change the column name of the single unit price 
  column in the sale order PDF.
* Adds a configuration option to enable or disable the single unit price column 
  in the sale order PDF.

Configuration
=============
* Sale > Configuration > Settings > Single Unit Price Column On Sale Order Print
* The column is disabled by default, enable it per company.
* The column name is a translated field on the company: to set it for another
  language, activate the language (Settings > Users & Companies > Languages),
  switch your own language (user menu) and save the setting. An empty value
  falls back to the translated default header "Single Unit Price".

Usage
=====


Known issues / Roadmap
======================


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