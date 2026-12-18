
import os
import argparse
import GE_dicom_TK

from GETK_helper import logging, logLevelConverter, GETK_Constants

### ====================================================================================================================
def _log_result(res, args):
        logging.info(f"RESULT {args.ACTION}: {res[GETK_Constants.Code] == 0}.")
        logging.info(res[GETK_Constants.Message])
        logging.info(f"Results are at: {res[GETK_Constants.Result]}.")
### ====================================================================================================================


##  ========= RUN ACTIONS =========
def runActions(args):

    ####
    logLevelConverter(args.LOG_LEVEL)
    if args.ACTION == 'FSC':
        if args.templatePath is None:
            args.templatePath = GE_dicom_TK.getImagePaths(args.exam, args.series)[0]
        res = GE_dicom_TK.GE_fix_special_characters_error(directoryDicomFilesToCorrect=args.inputPath,
                                                            dcmTemplateFile=args.templatePath,
                                                            DELETE_ORIGINALS=True)
        _log_result(res, args)
        ##
    elif args.ACTION == 'EXTRACT':
        if any([i is None for i in [args.outputPath, args.exam, args.series]]):
            raise ValueError(f"output, exam and series must all be set in arguments")
        res = GE_dicom_TK.extractSeriesToDirectory(args.exam, args.series, args.outputPath)
        _log_result(res, args)



### ====================================================================================================================
### ====================================================================================================================
# S T A R T
#
if __name__ == '__main__':
    # --------------------------------------------------------------------------
    #  ARGUMENT PARSING
    # --------------------------------------------------------------------------

    actions_doc = """    
    FSC = Fix special characters error (requires -i and [-t] or [-exam and -series] options)
    EXTRACT = Extract images matching exam and series (outputPath is required)
    """

    ap = argparse.ArgumentParser(description='Simple Python GE Toolkit - GETK')

    ap.add_argument('-i', dest='inputPath', help='Path to find dicoms (file or directory or tar or tar.gz or zip)', type=str, default=None)
    ap.add_argument('-o', dest='outputPath', help='Path for output - if set then will organise dicoms into this folder', type=str, default=None)
    ap.add_argument('-t', dest='templatePath', help='Path to template file', type=str, default=None)
    ap.add_argument('-exam', dest='exam', help='Exam number', type=int, default=None)
    ap.add_argument('-series', dest='series', help='Series number', type=int, default=None)

    ap.add_argument('-A', dest='ACTION', help='Action to execute: \n%s'%(actions_doc), type=str, required=True)
    # -- program behaviour guidence -- #
    ap.add_argument('-LOG', dest='LOG_LEVEL', help='Loglevel: 0=None, 1=WARNINGS, 2=INFO, 3=DEBUG (default INFO)', type=int, default=2)
    ##

    arguments = ap.parse_args()
    if arguments.inputPath is not None:
        arguments.inputPath = os.path.abspath(arguments.inputPath)
    if arguments.outputPath is not None:
        arguments.outputPath = os.path.abspath(arguments.outputPath)
    ## -------------

    runActions(arguments)