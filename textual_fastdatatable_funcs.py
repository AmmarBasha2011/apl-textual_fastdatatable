"""مولّد تلقائياً — مكتبة textual_fastdatatable لـ APL.

مكتبة textual_fastdatatable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textual_fastdatatable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTUAL_FASTDATATABLE_FUNCS = {
    "تيكستوال_فاستداتاتابل_باكيند_إنشاء_باكيند": "textual_fastdatatable.backend.create_backend",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند": "textual_fastdatatable.backend.ArrowBackend",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_أسقط_رو": "textual_fastdatatable.backend.ArrowBackend.drop_row",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_ألحق_روس": "textual_fastdatatable.backend.ArrowBackend.append_rows",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_ألحق_كولومن": "textual_fastdatatable.backend.ArrowBackend.append_column",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_جلب_رو_عند": "textual_fastdatatable.backend.ArrowBackend.get_row_at",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_جلب_سيل_عند": "textual_fastdatatable.backend.ArrowBackend.get_cell_at",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_جلب_كولومن_عند": "textual_fastdatatable.backend.ArrowBackend.get_column_at",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_حدّث_سيل": "textual_fastdatatable.backend.ArrowBackend.update_cell",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_رتّب": "textual_fastdatatable.backend.ArrowBackend.sort",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_فروم_باتشيس": "textual_fastdatatable.backend.ArrowBackend.from_batches",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_فروم_باركويت": "textual_fastdatatable.backend.ArrowBackend.from_parquet",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_فروم_بانداس": "textual_fastdatatable.backend.ArrowBackend.from_pandas",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_فروم_بيديكت": "textual_fastdatatable.backend.ArrowBackend.from_pydict",
    "تيكستوال_فاستداتاتابل_باكيند_ارو_باكيند_فروم_ريكوردس": "textual_fastdatatable.backend.ArrowBackend.from_records",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند": "textual_fastdatatable.backend.DataTableBackend",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_أسقط_رو": "textual_fastdatatable.backend.DataTableBackend.drop_row",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_ألحق_روس": "textual_fastdatatable.backend.DataTableBackend.append_rows",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_ألحق_كولومن": "textual_fastdatatable.backend.DataTableBackend.append_column",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_جلب_رو_عند": "textual_fastdatatable.backend.DataTableBackend.get_row_at",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_جلب_سيل_عند": "textual_fastdatatable.backend.DataTableBackend.get_cell_at",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_جلب_كولومن_عند": "textual_fastdatatable.backend.DataTableBackend.get_column_at",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_حدّث_سيل": "textual_fastdatatable.backend.DataTableBackend.update_cell",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_رتّب": "textual_fastdatatable.backend.DataTableBackend.sort",
    "تيكستوال_فاستداتاتابل_باكيند_بيانات_تابل_باكيند_فروم_بيديكت": "textual_fastdatatable.backend.DataTableBackend.from_pydict",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل": "textual_fastdatatable.data_table.DataTable",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_أضف_رو": "textual_fastdatatable.data_table.DataTable.add_row",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_أضف_روس": "textual_fastdatatable.data_table.DataTable.add_rows",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_أضف_كولومن": "textual_fastdatatable.data_table.DataTable.add_column",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_أضف_كولومنس": "textual_fastdatatable.data_table.DataTable.add_columns",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_احذف_رو": "textual_fastdatatable.data_table.DataTable.remove_row",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_انسخ_سيليكتيون": "textual_fastdatatable.data_table.DataTable.action_copy_selection",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_باج_دون": "textual_fastdatatable.data_table.DataTable.action_page_down",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_باج_وب": "textual_fastdatatable.data_table.DataTable.action_page_up",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_سكرول_نهاية": "textual_fastdatatable.data_table.DataTable.action_scroll_end",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_سكرول_هوم": "textual_fastdatatable.data_table.DataTable.action_scroll_home",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_سيليكت_كل": "textual_fastdatatable.data_table.DataTable.action_select_all",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_سيليكت_كورسور": "textual_fastdatatable.data_table.DataTable.action_select_cursor",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_التالي": "textual_fastdatatable.data_table.DataTable.action_cursor_next",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_بريف": "textual_fastdatatable.data_table.DataTable.action_cursor_prev",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_تابل_بدء": "textual_fastdatatable.data_table.DataTable.action_cursor_table_start",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_تابل_نهاية": "textual_fastdatatable.data_table.DataTable.action_cursor_table_end",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_دون": "textual_fastdatatable.data_table.DataTable.action_cursor_down",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_رو_بدء": "textual_fastdatatable.data_table.DataTable.action_cursor_row_start",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_رو_نهاية": "textual_fastdatatable.data_table.DataTable.action_cursor_row_end",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_وب": "textual_fastdatatable.data_table.DataTable.action_cursor_up",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_يسار": "textual_fastdatatable.data_table.DataTable.action_cursor_left",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_اكتيون_كورسور_يمين": "textual_fastdatatable.data_table.DataTable.action_cursor_right",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_امسح": "textual_fastdatatable.data_table.DataTable.clear",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_جلب_رو_عند": "textual_fastdatatable.data_table.DataTable.get_row_at",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_جلب_رو_هيغت": "textual_fastdatatable.data_table.DataTable.get_row_height",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_جلب_سيل_عند": "textual_fastdatatable.data_table.DataTable.get_cell_at",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_جلب_كولومن_عند": "textual_fastdatatable.data_table.DataTable.get_column_at",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_حدّث_سيل": "textual_fastdatatable.data_table.DataTable.update_cell",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_حدّث_سيل_عند": "textual_fastdatatable.data_table.DataTable.update_cell_at",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_رتّب": "textual_fastdatatable.data_table.DataTable.sort",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ريفريش_رو": "textual_fastdatatable.data_table.DataTable.refresh_row",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ريفريش_كوردينات": "textual_fastdatatable.data_table.DataTable.refresh_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ريفريش_كولومن": "textual_fastdatatable.data_table.DataTable.refresh_column",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ريفريش_مدى": "textual_fastdatatable.data_table.DataTable.refresh_range",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ريندير_أسطر": "textual_fastdatatable.data_table.DataTable.render_lines",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ريندير_سطر": "textual_fastdatatable.data_table.DataTable.render_line",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_ضبط_هوفير_ور_كورسور_فروم_ماوس": "textual_fastdatatable.data_table.DataTable.set_hover_or_cursor_from_mouse",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_فاليدات_سيليكتيون_انتشور_كوردينات": "textual_fastdatatable.data_table.DataTable.validate_selection_anchor_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_فاليدات_كورسور_كوردينات": "textual_fastdatatable.data_table.DataTable.validate_cursor_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_موف_كورسور": "textual_fastdatatable.data_table.DataTable.move_cursor",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_موف_كورسور_إلى_ماوس_دون": "textual_fastdatatable.data_table.DataTable.move_cursor_to_mouse_down",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_موف_كورسور_إلى_ماوس_وب": "textual_fastdatatable.data_table.DataTable.move_cursor_to_mouse_up",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_نوتيفي_ستيل_حدّث": "textual_fastdatatable.data_table.DataTable.notify_style_update",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_هل_فاليد_رو_فهرس": "textual_fastdatatable.data_table.DataTable.is_valid_row_index",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_هل_فاليد_كوردينات": "textual_fastdatatable.data_table.DataTable.is_valid_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_هل_فاليد_كولومن_فهرس": "textual_fastdatatable.data_table.DataTable.is_valid_column_index",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_ثابت_روس": "textual_fastdatatable.data_table.DataTable.watch_fixed_rows",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_ثابت_كولومنس": "textual_fastdatatable.data_table.DataTable.watch_fixed_columns",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_زيبرا_ستريبيس": "textual_fastdatatable.data_table.DataTable.watch_zebra_stripes",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_سيليكتيون_انتشور_كوردينات": "textual_fastdatatable.data_table.DataTable.watch_selection_anchor_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_شو_رو_لابيلس": "textual_fastdatatable.data_table.DataTable.watch_show_row_labels",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_شو_كورسور": "textual_fastdatatable.data_table.DataTable.watch_show_cursor",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_شو_هيدير": "textual_fastdatatable.data_table.DataTable.watch_show_header",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_كورسور_كوردينات": "textual_fastdatatable.data_table.DataTable.watch_cursor_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_كورسور_نوع": "textual_fastdatatable.data_table.DataTable.watch_cursor_type",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_واتش_هوفير_كوردينات": "textual_fastdatatable.data_table.DataTable.watch_hover_coordinate",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_رو_دويس_نوت_يكسيست": "textual_fastdatatable.data_table.RowDoesNotExist",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_رو_رينديرابليس": "textual_fastdatatable.data_table.RowRenderables",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_سيل_دويس_نوت_يكسيست": "textual_fastdatatable.data_table.CellDoesNotExist",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_كولومن_دويس_نوت_يكسيست": "textual_fastdatatable.data_table.ColumnDoesNotExist",
    "تيكستوال_فاستداتاتابل_بيجنوم_بيجنوم_إلى_بيثون": "textual_fastdatatable.bignum.bignum_to_python",
    "تيكستوال_فاستداتاتابل_بيجنوم_بيجنوم_خطأ": "textual_fastdatatable.bignum.BignumError",
    "تيكستوال_فاستداتاتابل_فاريانت_فاريانت_إلى_بيثون": "textual_fastdatatable.variant.variant_to_python",
    "تيكستوال_فاستداتاتابل_فاريانت_فاريانت_خطأ": "textual_fastdatatable.variant.VariantError",
    "تيكستوال_فاستداتاتابل_فورمات_ترونكات_إلى_أول_سطر": "textual_fastdatatable.format.truncate_to_first_line",
    "تيكستوال_فاستداتاتابل_فورمات_ترونكات_رينديرابل": "textual_fastdatatable.format.truncate_renderable",
    "تيكستوال_فاستداتاتابل_فورمات_ديسبلي_نص": "textual_fastdatatable.format.display_text",
    "تيكستوال_فاستداتاتابل_فورمات_سيل_فورماتير": "textual_fastdatatable.format.cell_formatter",
    "تيكستوال_فاستداتاتابل_فورمات_ميسور_ويدث": "textual_fastdatatable.format.measure_width",
    "تيكستوال_فاستداتاتابل_فورمات_يملك_سطر_بريك": "textual_fastdatatable.format.has_line_break",
    "تيكستوال_فاستداتاتابل_كولومن_كولومن": "textual_fastdatatable.column.Column",
    "تيكستوال_فاستداتاتابل_وكب_وكب_إلى_وكت": "textual_fastdatatable.wkb.wkb_to_wkt",
    "تيكستوال_فاستداتاتابل_وكب_وكب_خطأ": "textual_fastdatatable.wkb.WkbError",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_باركويت_فاريانت_اري": "textual_fastdatatable.extension_types.ParquetVariantArray",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_باركويت_فاريانت_اري_إلى_بيليست": "textual_fastdatatable.extension_types.ParquetVariantArray.to_pylist",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_باركويت_فاريانت_سكالار": "textual_fastdatatable.extension_types.ParquetVariantScalar",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_باركويت_فاريانت_سكالار_اس_بي": "textual_fastdatatable.extension_types.ParquetVariantScalar.as_py",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_باركويت_فاريانت_نوع": "textual_fastdatatable.extension_types.ParquetVariantType",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_جيو_ارو_وكب_سكالار": "textual_fastdatatable.extension_types.GeoArrowWkbScalar",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_جيو_ارو_وكب_سكالار_اس_بي": "textual_fastdatatable.extension_types.GeoArrowWkbScalar.as_py",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_جيو_ارو_وكب_نوع": "textual_fastdatatable.extension_types.GeoArrowWkbType",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_دوك_DB_بيجنوم_اري": "textual_fastdatatable.extension_types.DuckDBBignumArray",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_دوك_DB_بيجنوم_اري_إلى_بيليست": "textual_fastdatatable.extension_types.DuckDBBignumArray.to_pylist",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_دوك_DB_بيجنوم_سكالار": "textual_fastdatatable.extension_types.DuckDBBignumScalar",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_دوك_DB_بيجنوم_سكالار_اس_بي": "textual_fastdatatable.extension_types.DuckDBBignumScalar.as_py",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_دوك_DB_بيجنوم_نوع": "textual_fastdatatable.extension_types.DuckDBBignumType",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_كانونيكاليز": "textual_fastdatatable.extension_types.canonicalize",
}

TEXTUAL_FASTDATATABLE_CONSTS = {
    "تيكستوال_فاستداتاتابل_TYPE_تشيكينج": "textual_fastdatatable.TYPE_CHECKING",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_CELL_X_بادينج": "textual_fastdatatable.data_table.CELL_X_PADDING",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_MIN_تولتيب_كونتينت_هيغت": "textual_fastdatatable.data_table.MIN_TOOLTIP_CONTENT_HEIGHT",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_افتراضي_تولتيب_MAX_WIDTH": "textual_fastdatatable.data_table.DEFAULT_TOOLTIP_MAX_WIDTH",
    "تيكستوال_فاستداتاتابل_بيانات_تابل_بيانات_تابل_افتراضي_CSS": "textual_fastdatatable.data_table.DataTable.DEFAULT_CSS",
    "تيكستوال_فاستداتاتابل_فاريانت_MAX_نيستينج_DEPTH": "textual_fastdatatable.variant.MAX_NESTING_DEPTH",
    "تيكستوال_فاستداتاتابل_فورمات_MAX_ميسور_WIDTH": "textual_fastdatatable.format.MAX_MEASURE_WIDTH",
    "تيكستوال_فاستداتاتابل_فورمات_بيناري_بريفيو_BYTES": "textual_fastdatatable.format.BINARY_PREVIEW_BYTES",
    "تيكستوال_فاستداتاتابل_فورمات_مولتيلين_ماركير": "textual_fastdatatable.format.MULTILINE_MARKER",
    "تيكستوال_فاستداتاتابل_فورمات_مولتيلين_ماركير_STYLE": "textual_fastdatatable.format.MULTILINE_MARKER_STYLE",
    "تيكستوال_فاستداتاتابل_فورمات_مولتيلين_ماركير_WIDTH": "textual_fastdatatable.format.MULTILINE_MARKER_WIDTH",
    "تيكستوال_فاستداتاتابل_كولومن_CELL_X_بادينج": "textual_fastdatatable.column.CELL_X_PADDING",
    "تيكستوال_فاستداتاتابل_وكب_MAX_نيستينج_DEPTH": "textual_fastdatatable.wkb.MAX_NESTING_DEPTH",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_وباكوي_NAME": "textual_fastdatatable.extension_types.OPAQUE_NAME",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_يكستينسيون_NAME_KEY": "textual_fastdatatable.extension_types.EXTENSION_NAME_KEY",
    "تيكستوال_فاستداتاتابل_يكستينسيون_أنواع_يكستينسيون_ميتاداتا_KEY": "textual_fastdatatable.extension_types.EXTENSION_METADATA_KEY",
}

IMPORT_MODULES = ['textual_fastdatatable', 'textual_fastdatatable.backend', 'textual_fastdatatable.bignum', 'textual_fastdatatable.column', 'textual_fastdatatable.data_table', 'textual_fastdatatable.extension_types', 'textual_fastdatatable.format', 'textual_fastdatatable.variant', 'textual_fastdatatable.wkb']
IMPORT_CHECK = r"(?<![\w.])(?:textual_fastdatatable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTUAL_FASTDATATABLE_HELP = [
    "# textual_fastdatatable - مكتبة textual_fastdatatable للغة APL",
]

_TEXTUAL_FASTDATATABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textual_fastdatatable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTUAL_FASTDATATABLE_CONSTS:
        return TEXTUAL_FASTDATATABLE_CONSTS[word]
    if word in TEXTUAL_FASTDATATABLE_FUNCS:
        return TEXTUAL_FASTDATATABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTUAL_FASTDATATABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTUAL_FASTDATATABLE_TOKEN.sub(_textual_fastdatatable_replace, text)
