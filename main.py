"""主入口"""

from pathlib import Path
import pikepdf


def show_pdf_metadata(input_filename: str):
    """显示pdf的元数据"""
    with pikepdf.open(input_filename) as _pdf:
        with _pdf.open_metadata() as _metadata:
            print(_metadata)


def modify_pdf(
    input_filename: str, output_filename: str, producer: str = "", version: str = "1.4"
):
    """修改pdf的version"""
    # 打开 PDF
    with pikepdf.open(input_filename) as _pdf:
        # 1. 修改元数据 (Creator)
        # pikepdf 使用 open_metadata 接口同步处理 XMP 和 DocInfo
        del _pdf.Root.Metadata
        # del _pdf.docinfo
        # del pdf.
        with _pdf.open_metadata(set_pikepdf_as_editor=False) as _metadata:
            #   _metadata["xmp:ModifyDate"] = ""  # 设置修改日期
            #  _metadata["xmp:CreateDate"] = ""  # 设置创建日期
            # _metadata["xmp:MetadataDate"] = ""  # 设置元数据日期
            # _metadata["xmp:CreatorTool"] = creator  # 设置生成器
            _metadata["pdf:Producer"] = producer  # 设置标题

        # 2. 修改版本并保存
        # force_version 可以指定为 "1.4", "1.5", "1.6", "1.7" 等
        _pdf.save(output_filename, force_version=version)


if __name__ == "__main__":
    # 指定文件夹路径
    base_path = Path("pdf")

    # 1. 仅遍历当前目录下的文件 (不包含子文件夹)
    for file in base_path.glob("*.pdf"):
        if file.is_file():
            # print(f"文件全名: {file.absolute()}")
            # print(f"  文件全名: {file.name}")
            # print(f"  文件名: {file.stem}")
            # print(f"  文件后缀名: {file.suffix}")
            FIN = f"pdf/{file.name}"
            show_pdf_metadata(FIN)
            FOUT = f"/MyWorks/{file.stem}_新.pdf"
            print(f"{FIN}-->{FOUT}")
            modify_pdf(FIN, FOUT, producer="Skia/PDF m136")
            show_pdf_metadata(FOUT)

    # show_pdf_metadata("test.pdf")
    # show_pdf_metadata("test0.pdf")
    # show_pdf_metadata("test1.pdf")
    # show_pdf_metadata("test2.pdf")
