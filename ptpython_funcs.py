"""مولّد تلقائياً — مكتبة ptpython لـ APL.

مكتبة ptpython للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ptpython، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PTPYTHON_FUNCS = {
    "بتبيثون_برومبت_ستيل_I_بيثون_برومبت": "ptpython.prompt_style.IPythonPrompt",
    "بتبيثون_برومبت_ستيل_I_بيثون_برومبت_اوت_برومبت": "ptpython.prompt_style.IPythonPrompt.out_prompt",
    "بتبيثون_برومبت_ستيل_I_بيثون_برومبت_ين_2_برومبت": "ptpython.prompt_style.IPythonPrompt.in2_prompt",
    "بتبيثون_برومبت_ستيل_I_بيثون_برومبت_ين_برومبت": "ptpython.prompt_style.IPythonPrompt.in_prompt",
    "بتبيثون_برومبت_ستيل_برومبت_ستيل": "ptpython.prompt_style.PromptStyle",
    "بتبيثون_برومبت_ستيل_برومبت_ستيل_اوت_برومبت": "ptpython.prompt_style.PromptStyle.out_prompt",
    "بتبيثون_برومبت_ستيل_برومبت_ستيل_ين_2_برومبت": "ptpython.prompt_style.PromptStyle.in2_prompt",
    "بتبيثون_برومبت_ستيل_برومبت_ستيل_ين_برومبت": "ptpython.prompt_style.PromptStyle.in_prompt",
    "بتبيثون_برومبت_ستيل_كلاسيك_برومبت": "ptpython.prompt_style.ClassicPrompt",
    "بتبيثون_برومبت_ستيل_كلاسيك_برومبت_اوت_برومبت": "ptpython.prompt_style.ClassicPrompt.out_prompt",
    "بتبيثون_برومبت_ستيل_كلاسيك_برومبت_ين_2_برومبت": "ptpython.prompt_style.ClassicPrompt.in2_prompt",
    "بتبيثون_برومبت_ستيل_كلاسيك_برومبت_ين_برومبت": "ptpython.prompt_style.ClassicPrompt.in_prompt",
    "بتبيثون_برينتير_إنشاء_باجير_برومبت": "ptpython.printer.create_pager_prompt",
    "بتبيثون_برينتير_اوتبوت_برينتير": "ptpython.printer.OutputPrinter",
    "بتبيثون_برينتير_اوتبوت_برينتير_ديسبلي_استثناء": "ptpython.printer.OutputPrinter.display_exception",
    "بتبيثون_برينتير_اوتبوت_برينتير_ديسبلي_ستيل_اند_نص_توبليس": "ptpython.printer.OutputPrinter.display_style_and_text_tuples",
    "بتبيثون_برينتير_اوتبوت_برينتير_ديسبلي_نتيجة": "ptpython.printer.OutputPrinter.display_result",
    "بتبيثون_برينتير_باجير_نتيجة": "ptpython.printer.PagerResult",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت": "ptpython.python_input.PythonInput",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_أضف_مفتاح_بيندينج": "ptpython.python_input.PythonInput.add_key_binding",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_اقرأ": "ptpython.python_input.PythonInput.read",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_جلب_اوتبوت_برومبت": "ptpython.python_input.PythonInput.get_output_prompt",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_جلب_كومبيلير_أعلام": "ptpython.python_input.PythonInput.get_compiler_flags",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_جلب_ينبوت_برومبت": "ptpython.python_input.PythonInput.get_input_prompt",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_عند_ريسيت": "ptpython.python_input.PythonInput.on_reset",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_وس_كود_كولورستشيم": "ptpython.python_input.PythonInput.use_code_colorscheme",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_وس_وي_كولورستشيم": "ptpython.python_input.PythonInput.use_ui_colorscheme",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_ينتير_هيستوري": "ptpython.python_input.PythonInput.enter_history",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_ينستال_كود_كولورستشيم": "ptpython.python_input.PythonInput.install_code_colorscheme",
    "بتبيثون_بيثون_ينبوت_بيثون_ينبوت_ينستال_وي_كولورستشيم": "ptpython.python_input.PythonInput.install_ui_colorscheme",
    "بتبيثون_بيثون_ينبوت_خيار": "ptpython.python_input.Option",
    "بتبيثون_بيثون_ينبوت_خيار_فعّل_التالي": "ptpython.python_input.Option.activate_next",
    "بتبيثون_بيثون_ينبوت_خيار_فعّل_بريفياوس": "ptpython.python_input.Option.activate_previous",
    "بتبيثون_بيثون_ينبوت_خيار_كاتيجوري": "ptpython.python_input.OptionCategory",
    "بتبيثون_ريبل_بيثون_ريبل": "ptpython.repl.PythonRepl",
    "بتبيثون_ريبل_بيثون_ريبل_برينت_باجيناتيد_فورماتيد_نص": "ptpython.repl.PythonRepl.print_paginated_formatted_text",
    "بتبيثون_ريبل_بيثون_ريبل_جلب_كومبيلير_أعلام": "ptpython.repl.PythonRepl.get_compiler_flags",
    "بتبيثون_ريبل_بيثون_ريبل_شغّل": "ptpython.repl.PythonRepl.run",
    "بتبيثون_ريبل_بيثون_ريبل_شغّل_اسينك": "ptpython.repl.PythonRepl.run_async",
    "بتبيثون_ريبل_بيثون_ريبل_شغّل_اند_شو_يكسبريسيون": "ptpython.repl.PythonRepl.run_and_show_expression",
    "بتبيثون_ريبل_بيثون_ريبل_شغّل_اند_شو_يكسبريسيون_اسينك": "ptpython.repl.PythonRepl.run_and_show_expression_async",
    "بتبيثون_ريبل_بيثون_ريبل_يفال": "ptpython.repl.PythonRepl.eval",
    "بتبيثون_ريبل_بيثون_ريبل_يفال_اسينك": "ptpython.repl.PythonRepl.eval_async",
    "بتبيثون_ريبل_ريبل_يكسيت": "ptpython.repl.ReplExit",
    "بتبيثون_ريبل_شغّل_إعداد": "ptpython.repl.run_config",
    "بتبيثون_ريبل_يكسيت": "ptpython.repl.exit",
    "بتبيثون_ريبل_يمبيد": "ptpython.repl.embed",
    "بتبيثون_ريبل_ينابل_ديبريكاتيون_وارنينجس": "ptpython.repl.enable_deprecation_warnings",
    "بتبيثون_ستيل_جلب_كل_كود_ستيليس": "ptpython.style.get_all_code_styles",
    "بتبيثون_ستيل_جلب_كل_وي_ستيليس": "ptpython.style.get_all_ui_styles",
    "بتبيثون_ستيل_جينيرات_ستيل": "ptpython.style.generate_style",
    "بتبيثون_سيجناتوريس_باراميتير": "ptpython.signatures.Parameter",
    "بتبيثون_سيجناتوريس_جلب_سيجناتوريس_وسينج_جيدي": "ptpython.signatures.get_signatures_using_jedi",
    "بتبيثون_سيجناتوريس_جلب_سيجناتوريس_وسينج_يفال": "ptpython.signatures.get_signatures_using_eval",
    "بتبيثون_سيجناتوريس_سيجناتور": "ptpython.signatures.Signature",
    "بتبيثون_سيجناتوريس_سيجناتور_فروم_جيدي_سيجناتور": "ptpython.signatures.Signature.from_jedi_signature",
    "بتبيثون_سيجناتوريس_سيجناتور_فروم_ينسبيكت_سيجناتور": "ptpython.signatures.Signature.from_inspect_signature",
    "بتبيثون_فاليداتور_بيثون_فاليداتور": "ptpython.validator.PythonValidator",
    "بتبيثون_فاليداتور_بيثون_فاليداتور_فاليدات": "ptpython.validator.PythonValidator.validate",
    "بتبيثون_فيلتيرس_بيثون_ينبوت_صفّي": "ptpython.filters.PythonInputFilter",
    "بتبيثون_فيلتيرس_شو_دوكسترينج": "ptpython.filters.ShowDocstring",
    "بتبيثون_فيلتيرس_شو_سيجناتور": "ptpython.filters.ShowSignature",
    "بتبيثون_فيلتيرس_شو_سيديبار": "ptpython.filters.ShowSidebar",
    "بتبيثون_فيلتيرس_يملك_سيجناتور": "ptpython.filters.HasSignature",
    "بتبيثون_كومبليتير_بيثون_كومبليتير": "ptpython.completer.PythonCompleter",
    "بتبيثون_كومبليتير_بيثون_كومبليتير_جلب_كومبليتيونس": "ptpython.completer.PythonCompleter.get_completions",
    "بتبيثون_كومبليتير_جيدي_كومبليتير": "ptpython.completer.JediCompleter",
    "بتبيثون_كومبليتير_جيدي_كومبليتير_جلب_كومبليتيونس": "ptpython.completer.JediCompleter.get_completions",
    "بتبيثون_كومبليتير_ديكتيوناري_كومبليتير": "ptpython.completer.DictionaryCompleter",
    "بتبيثون_كومبليتير_ديكتيوناري_كومبليتير_جلب_كومبليتيونس": "ptpython.completer.DictionaryCompleter.get_completions",
    "بتبيثون_كومبليتير_ديكتيوناري_كومبليتير_يفال_يكسبريسيون": "ptpython.completer.DictionaryCompleter.eval_expression",
    "بتبيثون_كومبليتير_ريبر_فيليد_خطأ": "ptpython.completer.ReprFailedError",
    "بتبيثون_كومبليتير_كومبليت_بريفات_اتريبوتيس": "ptpython.completer.CompletePrivateAttributes",
    "بتبيثون_كومبليتير_هيد_بريفات_كومبليتير": "ptpython.completer.HidePrivateCompleter",
    "بتبيثون_كومبليتير_هيد_بريفات_كومبليتير_جلب_كومبليتيونس": "ptpython.completer.HidePrivateCompleter.get_completions",
    "بتبيثون_كونتريب_اسينكسش_ريبل_ريبل_SSH_سيرفير_سيسيون": "ptpython.contrib.asyncssh_repl.ReplSSHServerSession",
    "بتبيثون_كونتريب_اسينكسش_ريبل_ريبل_SSH_سيرفير_سيسيون_بيانات_ريسيفيد": "ptpython.contrib.asyncssh_repl.ReplSSHServerSession.data_received",
    "بتبيثون_كونتريب_اسينكسش_ريبل_ريبل_SSH_سيرفير_سيسيون_تيرمينال_حجم_تشانجيد": "ptpython.contrib.asyncssh_repl.ReplSSHServerSession.terminal_size_changed",
    "بتبيثون_كونتريب_اسينكسش_ريبل_ريبل_SSH_سيرفير_سيسيون_شيل_ريكويستيد": "ptpython.contrib.asyncssh_repl.ReplSSHServerSession.shell_requested",
    "بتبيثون_كونتريب_اسينكسش_ريبل_ريبل_SSH_سيرفير_سيسيون_كونيكتيون_ماد": "ptpython.contrib.asyncssh_repl.ReplSSHServerSession.connection_made",
    "بتبيثون_لياوت_إنشاء_يكسيت_كونفيرماتيون": "ptpython.layout.create_exit_confirmation",
    "بتبيثون_لياوت_بت_بيثون_لياوت": "ptpython.layout.PtPythonLayout",
    "بتبيثون_لياوت_بيثون_برومبت_مارجين": "ptpython.layout.PythonPromptMargin",
    "بتبيثون_لياوت_بيثون_سيديبار": "ptpython.layout.python_sidebar",
    "بتبيثون_لياوت_بيثون_سيديبار_نافيجاتيون": "ptpython.layout.python_sidebar_navigation",
    "بتبيثون_لياوت_بيثون_سيديبار_هيلب": "ptpython.layout.python_sidebar_help",
    "بتبيثون_لياوت_جلب_ينبوتمود_فراجمينتس": "ptpython.layout.get_inputmode_fragments",
    "بتبيثون_لياوت_ستاتوس_بار": "ptpython.layout.status_bar",
    "بتبيثون_لياوت_سيجناتور_تولبار": "ptpython.layout.signature_toolbar",
    "بتبيثون_لياوت_شو_سيديبار_بوتون_معلومات": "ptpython.layout.show_sidebar_button_info",
    "بتبيثون_لياوت_شو_كومبليتيونس_تولبار": "ptpython.layout.show_completions_toolbar",
    "بتبيثون_لياوت_شو_كومبليتيونس_مينو": "ptpython.layout.show_completions_menu",
    "بتبيثون_لياوت_شو_مولتي_كولومن_كومبليتيونس_مينو": "ptpython.layout.show_multi_column_completions_menu",
    "بتبيثون_لياوت_كومبليتيون_فيسواليساتيون": "ptpython.layout.CompletionVisualisation",
    "بتبيثون_لياوت_ميتا_ينتير_ميساج": "ptpython.layout.meta_enter_message",
    "بتبيثون_ليكسير_بتبيثون_ليكسير": "ptpython.lexer.PtpythonLexer",
    "بتبيثون_ليكسير_بتبيثون_ليكسير_ليكس_دوكومينت": "ptpython.lexer.PtpythonLexer.lex_document",
    "بتبيثون_مفتاح_بيندينجس_اوتو_نيولين": "ptpython.key_bindings.auto_newline",
    "بتبيثون_مفتاح_بيندينجس_حمّل_بيثون_بيندينجس": "ptpython.key_bindings.load_python_bindings",
    "بتبيثون_مفتاح_بيندينجس_حمّل_سيديبار_بيندينجس": "ptpython.key_bindings.load_sidebar_bindings",
    "بتبيثون_مفتاح_بيندينجس_حمّل_كونفيرم_يكسيت_بيندينجس": "ptpython.key_bindings.load_confirm_exit_bindings",
    "بتبيثون_هيستوري_بروسير_إنشاء_مفتاح_بيندينجس": "ptpython.history_browser.create_key_bindings",
    "بتبيثون_هيستوري_بروسير_بوردير": "ptpython.history_browser.BORDER",
    "بتبيثون_هيستوري_بروسير_بيثون_هيستوري": "ptpython.history_browser.PythonHistory",
    "بتبيثون_هيستوري_بروسير_جري_يكسيستينج_نص": "ptpython.history_browser.GrayExistingText",
    "بتبيثون_هيستوري_بروسير_جري_يكسيستينج_نص_ابلي_ترانسفورماتيون": "ptpython.history_browser.GrayExistingText.apply_transformation",
    "بتبيثون_هيستوري_بروسير_نتيجة_مارجين": "ptpython.history_browser.ResultMargin",
    "بتبيثون_هيستوري_بروسير_نتيجة_مارجين_إنشاء_مارجين": "ptpython.history_browser.ResultMargin.create_margin",
    "بتبيثون_هيستوري_بروسير_نتيجة_مارجين_جلب_ويدث": "ptpython.history_browser.ResultMargin.get_width",
    "بتبيثون_هيستوري_بروسير_نتيجة_مارجين_ينفاليداتيون_هاش": "ptpython.history_browser.ResultMargin.invalidation_hash",
    "بتبيثون_هيستوري_بروسير_هيستوري_لياوت": "ptpython.history_browser.HistoryLayout",
    "بتبيثون_هيستوري_بروسير_هيستوري_مابينج": "ptpython.history_browser.HistoryMapping",
    "بتبيثون_هيستوري_بروسير_هيستوري_مابينج_جلب_جديد_دوكومينت": "ptpython.history_browser.HistoryMapping.get_new_document",
    "بتبيثون_هيستوري_بروسير_هيستوري_مابينج_حدّث_افتراضي_بوفير": "ptpython.history_browser.HistoryMapping.update_default_buffer",
    "بتبيثون_هيستوري_بروسير_هيستوري_مارجين": "ptpython.history_browser.HistoryMargin",
    "بتبيثون_هيستوري_بروسير_هيستوري_مارجين_إنشاء_مارجين": "ptpython.history_browser.HistoryMargin.create_margin",
    "بتبيثون_هيستوري_بروسير_هيستوري_مارجين_جلب_ويدث": "ptpython.history_browser.HistoryMargin.get_width",
    "بتبيثون_وتيلس_بتريبر_إلى_ريبر": "ptpython.utils.ptrepr_to_repr",
    "بتبيثون_وتيلس_جلب_جيدي_سكريبت_فروم_دوكومينت": "ptpython.utils.get_jedi_script_from_document",
    "بتبيثون_وتيلس_دوكومينت_هل_مولتيلين_بيثون": "ptpython.utils.document_is_multiline_python",
    "بتبيثون_وتيلس_ونيندينت_كود": "ptpython.utils.unindent_code",
    "بتبيثون_وتيلس_يف_ماوسيدون": "ptpython.utils.if_mousedown",
    "بتبيثون_وتيلس_يملك_ونكلوسيد_براكيتس": "ptpython.utils.has_unclosed_brackets",
    "بتبيثون_يبيثون_I_بيثون_برومبت": "ptpython.ipython.IPythonPrompt",
    "بتبيثون_يبيثون_I_بيثون_برومبت_اوت_برومبت": "ptpython.ipython.IPythonPrompt.out_prompt",
    "بتبيثون_يبيثون_I_بيثون_برومبت_ين_2_برومبت": "ptpython.ipython.IPythonPrompt.in2_prompt",
    "بتبيثون_يبيثون_I_بيثون_برومبت_ين_برومبت": "ptpython.ipython.IPythonPrompt.in_prompt",
    "بتبيثون_يبيثون_I_بيثون_فاليداتور": "ptpython.ipython.IPythonValidator",
    "بتبيثون_يبيثون_I_بيثون_فاليداتور_فاليدات": "ptpython.ipython.IPythonValidator.validate",
    "بتبيثون_يبيثون_I_بيثون_ينبوت": "ptpython.ipython.IPythonInput",
    "بتبيثون_يبيثون_I_بيثون_ينبوت_جلب_كومبيلير_أعلام": "ptpython.ipython.IPythonInput.get_compiler_flags",
    "بتبيثون_يبيثون_إنشاء_كومبليتير": "ptpython.ipython.create_completer",
    "بتبيثون_يبيثون_إنشاء_ليكسير": "ptpython.ipython.create_lexer",
    "بتبيثون_يبيثون_إنشاء_يبيثون_جرامار": "ptpython.ipython.create_ipython_grammar",
    "بتبيثون_يبيثون_الياس_كومبليتير": "ptpython.ipython.AliasCompleter",
    "بتبيثون_يبيثون_الياس_كومبليتير_جلب_كومبليتيونس": "ptpython.ipython.AliasCompleter.get_completions",
    "بتبيثون_يبيثون_شغّل_ستارتوب_سكريبتس": "ptpython.ipython.run_startup_scripts",
    "بتبيثون_يبيثون_شغّل_يكسيك_أسطر": "ptpython.ipython.run_exec_lines",
    "بتبيثون_يبيثون_ماجيكس_كومبليتير": "ptpython.ipython.MagicsCompleter",
    "بتبيثون_يبيثون_ماجيكس_كومبليتير_جلب_كومبليتيونس": "ptpython.ipython.MagicsCompleter.get_completions",
    "بتبيثون_يبيثون_يمبيد": "ptpython.ipython.embed",
    "بتبيثون_يبيثون_ينتيراكتيف_شيل_يمبيد": "ptpython.ipython.InteractiveShellEmbed",
    "بتبيثون_يبيثون_ينتيراكتيف_شيل_يمبيد_برومبت_فور_كود": "ptpython.ipython.InteractiveShellEmbed.prompt_for_code",
    "بتبيثون_يبيثون_ينيتياليز_يكستينسيونس": "ptpython.ipython.initialize_extensions",
    "بتبيثون_يفينتلوب_ينبوثوك": "ptpython.eventloop.inputhook",
    "بتبيثون_ينتري_بوينتس_شغّل_بتبيثون_إنشاء_بارسير": "ptpython.entry_points.run_ptpython.create_parser",
    "بتبيثون_ينتري_بوينتس_شغّل_بتبيثون_جلب_إعداد_اند_هيستوري_ملف": "ptpython.entry_points.run_ptpython.get_config_and_history_file",
    "بتبيثون_ينتري_بوينتس_شغّل_بتبيثون_شغّل": "ptpython.entry_points.run_ptpython.run",
    "بتبيثون_ينتري_بوينتس_شغّل_بتيبيثون_شغّل": "ptpython.entry_points.run_ptipython.run",
}

PTPYTHON_CONSTS = {
    "بتبيثون_برومبت_ستيل_TYPE_تشيكينج": "ptpython.prompt_style.TYPE_CHECKING",
    "بتبيثون_برينتير_MAX_ريفورمات_SIZE": "ptpython.printer.MAX_REFORMAT_SIZE",
    "بتبيثون_بيثون_ينبوت_TYPE_تشيكينج": "ptpython.python_input.TYPE_CHECKING",
    "بتبيثون_بيثون_ينبوت_افتراضي_بوفير": "ptpython.python_input.DEFAULT_BUFFER",
    "بتبيثون_ريبل_افتراضي_إعداد_FILE": "ptpython.repl.DEFAULT_CONFIG_FILE",
    "بتبيثون_ريبل_كوراوتين_FLAG": "ptpython.repl.COROUTINE_FLAG",
    "بتبيثون_سيجناتوريس_TYPE_تشيكينج": "ptpython.signatures.TYPE_CHECKING",
    "بتبيثون_فيلتيرس_TYPE_تشيكينج": "ptpython.filters.TYPE_CHECKING",
    "بتبيثون_كومبليتير_TYPE_تشيكينج": "ptpython.completer.TYPE_CHECKING",
    "بتبيثون_لياوت_TYPE_تشيكينج": "ptpython.layout.TYPE_CHECKING",
    "بتبيثون_لياوت_افتراضي_بوفير": "ptpython.layout.DEFAULT_BUFFER",
    "بتبيثون_لياوت_سيرتش_بوفير": "ptpython.layout.SEARCH_BUFFER",
    "بتبيثون_مفتاح_بيندينجس_TYPE_تشيكينج": "ptpython.key_bindings.TYPE_CHECKING",
    "بتبيثون_مفتاح_بيندينجس_افتراضي_بوفير": "ptpython.key_bindings.DEFAULT_BUFFER",
    "بتبيثون_هيستوري_بروسير_HELP_TEXT": "ptpython.history_browser.HELP_TEXT",
    "بتبيثون_هيستوري_بروسير_TYPE_تشيكينج": "ptpython.history_browser.TYPE_CHECKING",
    "بتبيثون_هيستوري_بروسير_افتراضي_بوفير": "ptpython.history_browser.DEFAULT_BUFFER",
    "بتبيثون_هيستوري_بروسير_بوردير_LIGHT_فيرتيكال": "ptpython.history_browser.BORDER.LIGHT_VERTICAL",
    "بتبيثون_هيستوري_بروسير_بوردير_TOP_LEFT": "ptpython.history_browser.BORDER.TOP_LEFT",
    "بتبيثون_هيستوري_بروسير_بوردير_TOP_RIGHT": "ptpython.history_browser.BORDER.TOP_RIGHT",
    "بتبيثون_هيستوري_بروسير_بوردير_بوتوم_LEFT": "ptpython.history_browser.BORDER.BOTTOM_LEFT",
    "بتبيثون_هيستوري_بروسير_بوردير_بوتوم_RIGHT": "ptpython.history_browser.BORDER.BOTTOM_RIGHT",
    "بتبيثون_هيستوري_بروسير_بوردير_فيرتيكال": "ptpython.history_browser.BORDER.VERTICAL",
    "بتبيثون_هيستوري_بروسير_بوردير_هوريزونتال": "ptpython.history_browser.BORDER.HORIZONTAL",
    "بتبيثون_هيستوري_بروسير_هيستوري_COUNT": "ptpython.history_browser.HISTORY_COUNT",
    "بتبيثون_وتيلس_TYPE_تشيكينج": "ptpython.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['ptpython', 'ptpython.completer', 'ptpython.contrib.asyncssh_repl', 'ptpython.entry_points.run_ptipython', 'ptpython.entry_points.run_ptpython', 'ptpython.eventloop', 'ptpython.filters', 'ptpython.history_browser', 'ptpython.ipython', 'ptpython.key_bindings', 'ptpython.layout', 'ptpython.lexer', 'ptpython.printer', 'ptpython.prompt_style', 'ptpython.python_input', 'ptpython.repl', 'ptpython.signatures', 'ptpython.style', 'ptpython.utils', 'ptpython.validator']
IMPORT_CHECK = r"(?<![\w.])(?:ptpython)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PTPYTHON_HELP = [
    "# ptpython - مكتبة ptpython للغة APL",
]

_PTPYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ptpython_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PTPYTHON_CONSTS:
        return PTPYTHON_CONSTS[word]
    if word in PTPYTHON_FUNCS:
        return PTPYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PTPYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PTPYTHON_TOKEN.sub(_ptpython_replace, text)
