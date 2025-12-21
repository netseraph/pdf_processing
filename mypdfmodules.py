"""pdf操作模块"""

import pikepdf


def show_pdf_metadata(input_filename: str):
    """显示pdf的元数据"""
    with pikepdf.open(input_filename) as _pdf:
        with _pdf.open_metadata() as _metadata:
            print(_metadata)


def modify_pdf(
    input_filename: str, output_filename: str, producer: str = "", version: str = "1.4"
):
    """修改pdf的producer和version"""
    # 打开 PDF
    with pikepdf.open(input_filename) as _pdf:
        # 删除原有metadata
        del _pdf.Root.Metadata
        with _pdf.open_metadata(set_pikepdf_as_editor=False) as _metadata:

            _metadata["pdf:Producer"] = producer  # 制作程序Producer设置标题

        # 修改版本并保存
        # force_version 可以指定为 "1.4", "1.5", "1.6", "1.7" 等
        _pdf.save(output_filename, force_version=version)
