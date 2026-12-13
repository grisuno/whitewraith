module WhiteWraith;

export {
    redef enum Notice::Type += {
        WW_Tasking_Frame,
    };
}

event http_entity_data(c: connection, is_orig: bool, length: count, data: string)
{
    if ( ! is_orig )
        return;
    if ( /^WWT1/ in data )
        NOTICE([$note=WW_Tasking_Frame,
                $msg="WhiteWraith WWT1 tasking frame in HTTP body",
                $conn=c,
                $identifier=cat(c$id$orig_h)]);
}
