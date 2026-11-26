from collections import defaultdict
import math
import frappe
from frappe.utils.csvutils import read_csv_content
from frappe.utils import (getdate, cint, add_months, date_diff, add_days,
    nowdate, get_datetime_str, cstr, get_datetime, now_datetime, format_datetime,datetime,get_first_day,get_last_day,today)
from datetime import datetime
from datetime import timedelta
import locale
from datetime import date
from frappe.model.document import Document
import datetime 
import frappe,erpnext
from frappe.utils import cint
import json
from frappe.utils import date_diff, add_months,today,add_days,add_years,nowdate,flt
from frappe.model.mapper import get_mapped_doc
from frappe.utils.file_manager import get_file
from frappe.utils.csvutils import UnicodeWriter, read_csv_content
import datetime
from datetime import date,datetime,timedelta
import openpyxl
from openpyxl import Workbook
import openpyxl
import xlrd
import re
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import GradientFill, PatternFill
import pandas as pd
from frappe.utils import formatdate
from frappe.utils import now
from erpnext.setup.utils import get_exchange_rate
from erpnext.accounts.utils import (
    unlink_ref_doc_from_payment_entries
)

def remove_disabled_recipients(doc, method=None):
    """Remove disabled ERP users from Email Queue recipients so the queue does not error on send."""
    disabled = frappe.cache().get_value("teampro_disabled_users", expires=True)
    if disabled is None:
        disabled = set(frappe.get_all("User", filters={"enabled": 0}, pluck="name"))
        frappe.cache().set_value("teampro_disabled_users", disabled, expires_in_sec=300)
    doc.set("recipients", [r for r in doc.recipients if r.recipient not in disabled])
